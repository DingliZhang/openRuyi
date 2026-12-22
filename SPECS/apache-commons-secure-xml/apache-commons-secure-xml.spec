# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-secure-xml
Version:        1.1.1
Release:        %autorelease
Summary:        XML factory configuration for Java applications
License:        Apache-2.0
URL:            https://github.com/apache/commons-secure-xml
VCS:            git:https://github.com/apache/commons-secure-xml.git
#!RemoteAsset:  sha256:0d4f9c6d65973f08b657f87a48cac0a7d16555c139929fb448889c98653547fd
Source0:        https://codeload.github.com/apache/commons-secure-xml/tar.gz/refs/tags/rel/commons-secure-xml-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.sf.saxon:Saxon-HE)

%description
Apache Commons Secure XML configures JAXP factories and XML processors,
including SAX, DOM, StAX, XPath and XSLT implementations.

%prep
%autosetup -n commons-secure-xml-rel-commons-secure-xml-%{version}
# The parent is used for publishing, integration tests and site reports.
%pom_xpath_remove pom:parent
%pom_xpath_inject pom:project '<groupId>org.apache.commons</groupId>'
%pom_xpath_remove pom:build
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
