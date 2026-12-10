# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           datasketches-java
Version:        8.0.0
Release:        %autorelease
Summary:        Apache DataSketches core Java algorithms
License:        Apache-2.0
URL:            https://datasketches.apache.org/
VCS:            git:https://github.com/apache/datasketches-java.git
#!RemoteAsset:  sha256:458cb8ad750dbab6d97c880793bdd57f49b90048258adc619959181a90307d98
Source0:        %{maven_central_mirror}/org/apache/datasketches/datasketches-java/%{version}/datasketches-java-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.datasketches:datasketches-memory)

%description
Core sketch algorithms used by Apache Hive histogram statistics. This package
uses the modern Foreign Function and Memory API based datasketches-memory
implementation.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cat > datasketches-java.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.datasketches</groupId><artifactId>datasketches-java</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.datasketches</groupId><artifactId>datasketches-memory</artifactId><version>6.0.0</version></dependency></dependencies></project>
POM
%mvn_artifact datasketches-java.pom target/datasketches-java.jar

%build
install -d target/classes
mem=$(xmvn-resolve org.apache.datasketches:datasketches-memory)
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 24 -encoding UTF-8 -cp "$mem" -d target/classes @target/sources
jar --create --file target/datasketches-java.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/datasketches-java.jar | grep -Fx 'org/apache/datasketches/kll/KllFloatsSketch.class'
mem=$(xmvn-resolve org.apache.datasketches:datasketches-memory)
cat > TestKll.java <<'JAVA'
import org.apache.datasketches.kll.KllFloatsSketch;
import org.apache.datasketches.memory.Memory;
public class TestKll {
  public static void main(String[] args) {
    KllFloatsSketch sketch = KllFloatsSketch.newHeapInstance();
    for (int i = 1; i <= 100; i++) {
      sketch.update(i);
    }
    KllFloatsSketch copy = KllFloatsSketch.heapify(Memory.wrap(sketch.toByteArray()));
    float median = copy.getQuantile(0.5);
    if (copy.getN() != 100 || median < 40 || median > 60) {
      throw new AssertionError("KLL round-trip smoke test failed");
    }
  }
}
JAVA
javac --release 24 -cp "target/datasketches-java.jar:$mem" TestKll.java
java -cp "target/datasketches-java.jar:$mem:." TestKll

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
