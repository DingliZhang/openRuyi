# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           reflections
Version:        0.10.2
Release:        %autorelease
Summary:        Java runtime metadata analysis library
License:        WTFPL OR Apache-2.0
URL:            https://github.com/ronmamo/reflections
VCS:            git:https://github.com/ronmamo/reflections.git
#!RemoteAsset:  sha256:7c8f0b91e298556ac8eebcbbb33de537baa146d80a7e5a6500e44cd8f76a91f4
Source0:        %{maven_central_mirror}/org/reflections/reflections/%{version}/reflections-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Reflections scans Java class metadata at runtime. Apache Hive uses it to
discover DDL analyzers and operations. This build removes the optional JBoss
VFS backend because that container-specific integration is not used by Hive.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -f org/reflections/vfs/JbossDir.java org/reflections/vfs/JbossFile.java org/reflections/serializers/XmlSerializer.java
python3 - <<'PYREFLECTIONS'
from pathlib import Path
p = Path('org/reflections/vfs/Vfs.java')
s = p.read_text()
s = s.replace('return JbossDir.createDir(url);', 'return null;')
assert 'JbossDir' not in s
p.write_text(s)
p = Path('org/reflections/Reflections.java')
s = p.read_text()
s = s.replace('import org.reflections.serializers.XmlSerializer;\n', 'import org.reflections.serializers.JavaCodeSerializer;\n')
s = s.replace('new XmlSerializer()', 'new JavaCodeSerializer()')
assert 'import org.reflections.serializers.XmlSerializer' not in s
assert 'new XmlSerializer()' not in s
p.write_text(s)
PYREFLECTIONS
cat > reflections.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.reflections</groupId><artifactId>reflections</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.javassist</groupId><artifactId>javassist</artifactId><version>3.30.2-GA</version></dependency><dependency><groupId>com.google.code.findbugs</groupId><artifactId>jsr305</artifactId><version>3.0.2</version></dependency><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency><dependency><groupId>com.google.code.gson</groupId><artifactId>gson</artifactId><version>2.9.0</version></dependency></dependencies></project>
POM
%mvn_artifact reflections.pom target/reflections.jar

%build
install -d target/classes
cp=''
for coordinate in \
    org.javassist:javassist \
    com.google.code.gson:gson \
    org.slf4j:slf4j-api \
    com.google.code.findbugs:jsr305 \
    javax.annotation:javax.annotation-api \
    javax.servlet:javax.servlet-api; do
    jar=$(xmvn-resolve "$coordinate")
    if [ -z "$cp" ]; then cp=$jar; else cp="$cp:$jar"; fi
done
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$cp" -d target/classes @target/sources
jar --create --file target/reflections.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/reflections.jar | grep -Fx 'org/reflections/Reflections.class'
! jar tf target/reflections.jar | grep -q 'JbossDir'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
