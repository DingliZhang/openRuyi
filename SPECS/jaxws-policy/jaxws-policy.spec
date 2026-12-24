# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jaxws-policy
Version:        2.7.10
Release:        %autorelease
Summary:        Web Services Policy implementation for Metro
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/metro-policy
VCS:            git:https://github.com/eclipse-ee4j/metro-policy.git
#!RemoteAsset:  sha256:d86d720119e807dbd0b162d2dfac38ab27dc155288fc2ac8384246ae19e95fe4
Source0:        https://codeload.github.com/eclipse-ee4j/metro-policy/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(com.sun.istack:istack-commons-maven-plugin)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)

%description
The policy runtime parses, normalizes and processes WS-Policy expressions
and policy attachments for Java XML web services.

%prep
%autosetup -n metro-policy-%{version}
mv policy/{pom.xml,src,Licenses} .
rm src/main/java/module-info.java
# The upstream JDK lint switch contains a colon in its XML element name.
sed -i '/<Xlint:all\/>/d' pom.xml
# Retain the upstream resource-bundle generator.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId!='istack-commons-maven-plugin']"
%pom_change_dep com.sun.xml.bind:jaxb-impl org.glassfish.jaxb:jaxb-runtime:any
%pom_add_dep com.sun.istack:istack-commons-runtime

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
