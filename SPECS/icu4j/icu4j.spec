# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           icu4j
Version:        77.1
Release:        %autorelease
Summary:        International Components for Unicode for Java
License:        Unicode-3.0
URL:            https://icu.unicode.org/
VCS:            git:https://github.com/unicode-org/icu.git
#!RemoteAsset:  sha256:2dd9da85182efca525aa269db573e0ed54943767d6af3afc50d0ede51e63d01a
Source0:        %{maven_central_mirror}/com/ibm/icu/icu4j/%{version}/icu4j-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
ICU4J provides Unicode, globalization, collation, formatting, and text
processing services for Java applications.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > icu4j.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.ibm.icu</groupId><artifactId>icu4j</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/icu4j.jar -C target/classes .
%mvn_artifact icu4j.pom target/icu4j.jar
%install
%mvn_install
%check
jar tf target/icu4j.jar | grep -Fx 'com/ibm/icu/util/ULocale.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
