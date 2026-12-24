# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           xml-commons-apis
Version:        1.4.01
Release:        %autorelease
Summary:        XML processing interfaces from Apache XML Commons
License:        Apache-2.0 AND W3C AND LicenseRef-openRuyi-Public-Domain
URL:            https://xerces.apache.org/xml-commons/
VCS:            svn:https://svn.apache.org/repos/asf/xerces/xml-commons/trunk/
#!RemoteAsset:  sha256:d34bd88dc89c5c1ed2545ec5c61e4606fc28beb200a6fecf8c3ed17694181866
Source0:        https://archive.apache.org/dist/xerces/xml-commons/xml-commons-external-%{version}-src.tar.gz
#!RemoteAsset:  sha256:09a82ff150ac86bfa31145e0a6afd89a02e4504785f5da112e4fae1425020e92
Source1:        https://maven.aliyun.com/repository/central/xml-apis/xml-apis/%{version}/xml-apis-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=ISO-8859-1

BuildRequires:  maven-local

%description
XML Commons supplies the standard DOM, SAX and JAXP interfaces used by
XML parsers and transformers.

%prep
%autosetup -c
cp -p %{SOURCE1} pom.xml
mkdir -p src/main/java
mv javax org src/main/java/
sed -i '/^Created-By:/d' manifest.commons
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>manifest.commons</manifestFile></archive></configuration>'

sed -i 's/\r$//' README.dom.txt README.sax.txt

# This source archive includes the SVG, SMIL and DOM extension interfaces.
%mvn_alias xml-apis:xml-apis xml-apis:xml-apis-ext

%files -f .mfiles
%doc README.dom.txt README.sax.txt
%license LICENSE LICENSE.* NOTICE

%changelog
%autochangelog
