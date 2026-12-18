# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xstream
Version:        1.4.21
Release:        %autorelease
Summary:        Java library for serializing objects to XML
License:        BSD-3-Clause
URL:            https://x-stream.github.io/
VCS:            git:https://github.com/x-stream/xstream.git
#!RemoteAsset:  sha256:ee6d1f60c14ec971108308512c6d98a0ca996a66c302de9016c1f3283e80bf18
Source0:        https://codeload.github.com/x-stream/xstream/tar.gz/refs/tags/XSTREAM_1_4_21#/xstream-XSTREAM_1_4_21.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(dom4j:dom4j)
BuildRequires:  mvn(io.github.x-stream:mxparser)
BuildRequires:  mvn(javax.activation:javax.activation-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(net.sf.kxml:kxml2-min)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.jdom:jdom)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(xmlpull:xmlpull)
BuildRequires:  mvn(xom:xom)
BuildRequires:  mvn(xpp3:xpp3_min)

%description
XStream converts Java objects to and from XML. The library supports
custom converters, object graphs and several XML parsing backends.

%prep
%autosetup -n xstream-XSTREAM_1_4_21
%pom_disable_module xstream-benchmark
%pom_disable_module xstream-hibernate
%pom_xpath_remove '/pom:project/pom:profiles|/pom:project/pom:build/pom:plugins|/pom:project/pom:build/pom:pluginManagement'
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:profiles' xstream
%pom_xpath_remove "pom:dependency[pom:scope='test' or pom:groupId='junit' or pom:groupId='jmock']" xstream

# The JDK supplies StAX. Use Woodstox in place of the obsolete BEA provider.
%pom_remove_dep stax:stax-api xstream
%pom_change_dep stax:stax com.fasterxml.woodstox:woodstox-core:any xstream
rm xstream/src/java/com/thoughtworks/xstream/io/xml/BEAStaxDriver.java
%pom_change_dep cglib:cglib-nodep cglib:cglib:any xstream
%pom_change_dep javax.activation:activation javax.activation:javax.activation-api:any xstream
%pom_add_dep xmlpull:xmlpull xstream

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
