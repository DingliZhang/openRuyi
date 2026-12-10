# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           datasketches-memory
Version:        6.0.0
Release:        %autorelease
Summary:        DataSketches memory abstraction library
License:        Apache-2.0
URL:            https://datasketches.apache.org/
VCS:            git:https://github.com/apache/datasketches-memory.git
#!RemoteAsset:  sha256:3a4b3dac7422185f8aba629f77b9bb250ea22222431152e7ff2589487b1756b4
Source0:        %{maven_central_mirror}/org/apache/datasketches/datasketches-memory/%{version}/datasketches-memory-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Memory abstractions used by Apache DataSketches. This build uses the Foreign
Function and Memory API instead of the obsolete sun.misc.Unsafe backend. The
single removed MemorySegment.segmentOffset API is replaced with an address
delta; that method has no users in the DataSketches Java version built for
this repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
python3 - <<'PYMEMORY'
from pathlib import Path
p = Path('org/apache/datasketches/memory/internal/ResourceImpl.java')
s = p.read_text()
old = 'return this.seg.segmentOffset(that2.seg);'
new = 'return this.seg.address() - that2.seg.address();'
assert old in s, 'MemorySegment offset patch anchor not found'
p.write_text(s.replace(old, new, 1))
PYMEMORY
cat > datasketches-memory.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.datasketches</groupId><artifactId>datasketches-memory</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact datasketches-memory.pom target/datasketches-memory.jar

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 24 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/datasketches-memory.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/datasketches-memory.jar | grep -Fx 'org/apache/datasketches/memory/Memory.class'
cat > TestMemory.java <<'JAVA'
import org.apache.datasketches.memory.Memory;
public class TestMemory {
  public static void main(String[] args) {
    byte[] data = { 1, 2, 3 };
    if (Memory.wrap(data).getByte(1) != 2) {
      throw new AssertionError("DataSketches memory smoke test failed");
    }
  }
}
JAVA
javac --release 24 -cp target/datasketches-memory.jar TestMemory.java
java -cp target/datasketches-memory.jar:. TestMemory

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
