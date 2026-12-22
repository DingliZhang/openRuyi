# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dom4j
Version:        2.2.0
Release:        %autorelease
Summary:        Java framework for reading, writing and querying XML
License:        LicenseRef-openRuyi-DOM4J
URL:            https://dom4j.github.io/
VCS:            git:https://github.com/dom4j/dom4j.git
#!RemoteAsset:  sha256:12479ae45111846eeecff25db5e7a58fc5268e8064f9e998c68322a60eb671f7
Source0:        https://codeload.github.com/dom4j/dom4j/tar.gz/refs/tags/version/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:e7fdd028dc3dc995d7ea7b9b4c4e23c467cc53114f3a322610c4ca46035c49dc
Source1:        https://maven.aliyun.com/repository/central/org/dom4j/dom4j/%{version}/dom4j-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.relaxng:relaxngDatatype)
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(net.java.dev.msv:xsdlib)
BuildRequires:  mvn(pull-parser:pull-parser)
BuildRequires:  mvn(xmlpull:xmlpull)
BuildRequires:  mvn(xpp3:xpp3_min)

%description
dom4j provides a Java object model for XML with XPath support, XML Schema
datatypes and adapters for DOM, SAX, StAX, JAXB and XML pull parsers.

%prep
%autosetup -n dom4j-version-%{version}
rm -r gradle gradlew gradlew.bat
install -pm 0644 %{SOURCE1} pom.xml
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4
%pom_add_plugin :maven-jar-plugin . '
  <configuration><archive><manifestEntries>
    <Automatic-Module-Name>org.dom4j</Automatic-Module-Name>
  </manifestEntries></archive></configuration>'

# XPP3Reader uses the API and discovers the MXParser provider via SPI.
%pom_change_dep xpp3:xpp3 xmlpull:xmlpull:any
%pom_add_dep xpp3:xpp3_min::runtime . '<optional>true</optional>'
%pom_add_dep com.github.relaxng:relaxngDatatype . '<optional>true</optional>'
%mvn_alias org.dom4j:dom4j dom4j:dom4j

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
