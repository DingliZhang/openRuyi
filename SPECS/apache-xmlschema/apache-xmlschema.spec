# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-xmlschema
Version:        2.3.3
Release:        %autorelease
Summary:        Apache XML Schema object model for Java
License:        Apache-2.0
URL:            https://github.com/apache/ws-xmlschema
VCS:            git:https://github.com/apache/ws-xmlschema.git
#!RemoteAsset:  sha256:6c4b136890084ee8945c76dc30fa5a8052984feba6517cf1ed168a6a24c8ab3e
Source0:        https://codeload.github.com/apache/ws-xmlschema/tar.gz/refs/tags/xmlschema-%{version}#/ws-xmlschema-xmlschema-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache:apache:pom:40)

%description
Apache XmlSchema provides a Java object model for reading, writing
and traversing XML Schema documents.

%prep
%autosetup -n ws-xmlschema-xmlschema-%{version}
%pom_xpath_remove "pom:modules/pom:module[.!='xmlschema-core']"
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-assembly-plugin xmlschema-core

%files -f .mfiles
%doc README.txt
%license xmlschema-core/target/classes/META-INF/LICENSE xmlschema-core/target/classes/META-INF/NOTICE

%changelog
%autochangelog
