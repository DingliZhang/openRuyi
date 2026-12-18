# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hisrc-basicjaxb
Version:        2.2.1
Release:        %autorelease
Summary:        JAXB schema compiler plugins, tools and runtime
License:        BSD-3-Clause
URL:            https://github.com/patrodyne/hisrc-basicjaxb
VCS:            git:https://github.com/patrodyne/hisrc-basicjaxb.git
#!RemoteAsset:  sha256:156674b5c5c225cab8042c66b06877f87da0579d6c29488b369a9a83bb2f00a4
Source0:        https://codeload.github.com/patrodyne/hisrc-basicjaxb/tar.gz/refs/tags/%{version}#/hisrc-basicjaxb-%{version}.tar.gz
Patch2001:      2001-use-javaparser3.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
HiSrc BasicJAXB provides JAXB runtime helpers, Ant tasks and extensions
for the XJC schema compiler. Its plugins support inheritance, equality,
copying and simplified bindings for generated Java classes.

%prep
%autosetup -p1
%pom_disable_module shaded
%pom_disable_module testing
# Select the Jakarta and SLF4J generations with coinstalled compatibility APIs.
%pom_xpath_set pom:properties/pom:activation-api.version 2
%pom_xpath_set pom:properties/pom:jaxb-api.version 4
%pom_xpath_set pom:properties/pom:jaxb-imp.version 4
%pom_xpath_set pom:properties/pom:slf4j.version 2
%pom_change_dep com.google.code.javaparser:javaparser com.github.javaparser:javaparser-core:any . plugins
# Use Maven's normal jar lifecycle without release, site or diagram generation.
%pom_xpath_remove pom:build . plugins runtime
# The sample Swing explorer bundles icons without their license list.
rm -r runtime/src/main/java/org/patrodyne/jvnet/basicjaxb/explore \
    runtime/src/main/resources/org/patrodyne/jvnet/basicjaxb/explore

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
