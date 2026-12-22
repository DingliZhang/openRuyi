# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           batik
Version:        1.20
Release:        %autorelease
Summary:        SVG toolkit and rasterizer for Java
License:        Apache-2.0
URL:            https://xmlgraphics.apache.org/batik/
VCS:            git:https://github.com/apache/xmlgraphics-batik.git
#!RemoteAsset:  sha256:95d46a238ecbbe8abe1c2957b0bdf09bf7d60cb844fa23dec0cf7b35525bfd53
Source0:        https://archive.apache.org/dist/xmlgraphics/batik/source/batik-src-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.xmlgraphics:xmlgraphics-commons)
BuildRequires:  mvn(org.mozilla:rhino)
BuildRequires:  mvn(org.python:jython)
BuildRequires:  mvn(xml-apis:xml-apis)
BuildRequires:  mvn(xml-apis:xml-apis-ext)

%description
Apache Batik provides the SVG DOM and implementations for generating,
manipulating, rendering and converting SVG images. It includes a browser
and command-line conversion tools.

%prep
%autosetup -n batik-%{version}
# Preserve the automatic Java module names supplied by maven-jar-plugin.
# The application modules use the individual libraries directly.
%pom_disable_module batik-all
%pom_xpath_remove "pom:modules/pom:module[starts-with(.,'batik-test')]"
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_xpath_remove -r "/pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-jar-plugin' and pom:artifactId!='maven-compiler-plugin']|/pom:project/pom:profiles"
# Install the public libraries with the upstream license notices.
for module in batik-*/src/main; do
    test "$module" != batik-shared-resources/src/main || continue
    mkdir -p "$module/resources/META-INF"
    cp -p LICENSE NOTICE "$module/resources/META-INF/"
done

%files -f .mfiles
%doc README
%license LICENSE NOTICE

%changelog
%autochangelog
