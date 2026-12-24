# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jaxb-dtd-parser
Version:        1.5.1
Release:        %autorelease
Summary:        DTD parser for Java XML binding tools
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-dtd-parser
VCS:            git:https://github.com/eclipse-ee4j/jaxb-dtd-parser.git
#!RemoteAsset:  sha256:9c84a170e3f88b0281870ee9425311f2c3b5e1464a66c62657e269a29dcb6920
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-dtd-parser/tar.gz/refs/tags/%{version}#/jaxb-dtd-parser-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  dtd-parser/pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)

%description
The DTD parser reads XML document type declarations and provides the
event API used by the XJC schema compiler.

%prep
%autosetup -n %{name}-%{version}
%pom_remove_plugin :spotbugs-maven-plugin dtd-parser
%pom_remove_plugin :glassfish-copyright-maven-plugin dtd-parser
%pom_remove_plugin :buildnumber-maven-plugin dtd-parser
%pom_remove_plugin :maven-source-plugin dtd-parser
%pom_remove_plugin :maven-javadoc-plugin dtd-parser
%pom_xpath_remove pom:Implementation-Build-Id dtd-parser
# JDK 25 treats rows of slashes as dangling Markdown Javadoc.
sed -i "s/-Xlint:all</-Xlint:all,-dangling-doc-comments</" dtd-parser/pom.xml

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
