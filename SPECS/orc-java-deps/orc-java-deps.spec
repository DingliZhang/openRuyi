# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           orc-java-deps
Version:        1.0
Release:        %autorelease
Summary:        Small Java libraries required by Apache ORC
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/stephencolebourne
#!RemoteAsset:  sha256:a1c0e9e567f402193b3b97e0259e11ca5a8dc01ed1b7558d9bed3b6df17129dd
Source0:        %{maven_central_mirror}/org/joda/joda-convert/2.2.3/joda-convert-2.2.3-sources.jar
#!RemoteAsset:  sha256:7b0ab34cacc3fb135b390e4011d055bd87bdefdd2ef74922383fb1737ec6ed12
Source1:        %{maven_central_mirror}/org/threeten/threeten-extra/1.8.0/threeten-extra-1.8.0-sources.jar
Source2:        LICENSE-apache
Source3:        LICENSE-threeten.txt
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Joda-Convert and ThreeTen-Extra built from source for Apache ORC.

%prep
%autosetup -c -T
install -d joda-convert threeten-extra
(cd joda-convert && unzip -q %{SOURCE0})
(cd threeten-extra && unzip -q %{SOURCE1})
cp -p %{SOURCE2} LICENSE-apache.txt
cp -p %{SOURCE3} LICENSE-threeten.txt

%build
install -d target/joda-classes target/threeten-classes
find joda-convert/org -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/joda-sources
javac --release 8 -encoding UTF-8 -d target/joda-classes @target/joda-sources
jar --create --file target/joda-convert.jar -C target/joda-classes .
find threeten-extra/org -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/threeten-sources
javac --release 8 -encoding UTF-8 -cp target/joda-classes -d target/threeten-classes @target/threeten-sources
jar --create --file target/threeten-extra.jar -C target/threeten-classes .
cat > joda-convert.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.joda</groupId><artifactId>joda-convert</artifactId><version>2.2.3</version><packaging>jar</packaging></project>
POM
cat > threeten-extra.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.threeten</groupId><artifactId>threeten-extra</artifactId><version>1.8.0</version><packaging>jar</packaging><dependencies><dependency><groupId>org.joda</groupId><artifactId>joda-convert</artifactId><version>2.2.3</version></dependency></dependencies></project>
POM
%mvn_artifact joda-convert.pom target/joda-convert.jar
%mvn_artifact threeten-extra.pom target/threeten-extra.jar

%install
%mvn_install

%check
jar tf target/joda-convert.jar | grep -Fx 'org/joda/convert/FromString.class'
jar tf target/threeten-extra.jar | grep -Fx 'org/threeten/extra/Days.class'

%files -f .mfiles
%license LICENSE-apache.txt LICENSE-threeten.txt

%changelog
%autochangelog
