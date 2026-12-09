# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-jexl
Version:        2.1.1
Release:        %autorelease
Summary:        Apache Commons JEXL expression language
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-jexl/
#!RemoteAsset:  sha256:2c41a7daee30511a93f6a7de0e7dbba1726d7e2b418ab38c1f4741f1b06f1ee4
Source0:        https://maven.aliyun.com/repository/central/org/apache/commons/commons-jexl/%{version}/commons-jexl-%{version}-sources.jar
Source1:        commons-jexl.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-logging:commons-logging)

%description
Apache Commons JEXL expression language built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
if test -f META-INF/LICENSE.txt; then cp -p META-INF/LICENSE.txt LICENSE; elif test -f META-INF/LICENSE; then cp -p META-INF/LICENSE LICENSE; else cp -p META-INF/LICENSE.txt LICENSE; fi



%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve commons-logging:commons-logging)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/commons-jexl.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/commons-jexl.jar

%install
%mvn_install

%check
jar tf target/commons-jexl.jar | grep -Fx 'org/apache/commons/jexl2/JexlEngine.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
