# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           xbean-asm9-shaded
Version:        4.28
Release:        %autorelease
Summary:        Apache XBean shaded ASM 9 library
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://geronimo.apache.org/xbean/
VCS:            git:https://github.com/apache/geronimo-xbean.git
#!RemoteAsset:  sha256:768d750e516732e82d5762d8b6dbf2b2b1b629e705885b46098cd431938d2621
Source0:        %{maven_central_mirror}/org/apache/xbean/xbean-asm9-shaded/%{version}/xbean-asm9-shaded-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Apache XBean shaded ASM 9 bytecode library. The upstream build relocates the
ASM sources during shading; this package performs the same package relocation
textually before compiling the sources.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cp -p META-INF/NOTICE NOTICE
cat > xbean-asm9-shaded.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.xbean</groupId>
  <artifactId>xbean-asm9-shaded</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
</project>
POM
cp -a org workorg
python3 - <<'PATCH'
import os
for root, dirs, files in os.walk('workorg'):
    for name in files:
        if not name.endswith('.java'):
            continue
        path = os.path.join(root, name)
        s = open(path, encoding='utf-8').read()
        s = s.replace('org.objectweb.asm', 'org.apache.xbean.asm9')
        open(path, 'w', encoding='utf-8').write(s)
PATCH

%build
install -d target/classes
find workorg -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/xbean-asm9-shaded.jar -C target/classes .
%mvn_artifact xbean-asm9-shaded.pom target/xbean-asm9-shaded.jar

%install
%mvn_install

%check
jar tf target/xbean-asm9-shaded.jar | grep -Fx 'org/apache/xbean/asm9/ClassReader.class'
! jar tf target/xbean-asm9-shaded.jar | grep -q '^org/objectweb/asm/'

%files -f .mfiles
%doc NOTICE
%license LICENSE

%changelog
%autochangelog
