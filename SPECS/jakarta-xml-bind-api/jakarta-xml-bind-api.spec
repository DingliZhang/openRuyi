# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-xml-bind-api
Version:        2.3.3
Release:        %autorelease
Summary:        Jakarta XML Binding API
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaxb-api
#!RemoteAsset:  sha256:6da17f357f2e37a53ddeefb2d7445c1da550e50119fe87e0b4c7f275dc48b3cb
Source0:        https://maven.aliyun.com/repository/central/jakarta/xml/bind/jakarta.xml.bind-api/%{version}/jakarta.xml.bind-api-%{version}-sources.jar
Source1:        jakarta.xml.bind-api.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Jakarta XML Binding API built from upstream Java sources for the offline Maven
package repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.md LICENSE

%build
install -d target/classes
find javax -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/jakarta.xml.bind-api.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/jakarta.xml.bind-api.jar

%install
%mvn_install

%check
jar tf target/jakarta.xml.bind-api.jar | grep -Fx 'javax/xml/bind/JAXBContext.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
