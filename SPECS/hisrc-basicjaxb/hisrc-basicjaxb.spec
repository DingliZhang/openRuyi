# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hisrc-basicjaxb
Version:        3.0.0
Release:        %autorelease
Summary:        JAXB schema compiler plugins, tools and runtime
License:        BSD-3-Clause
URL:            https://github.com/patrodyne/hisrc-basicjaxb
VCS:            git:https://github.com/patrodyne/hisrc-basicjaxb.git
#!RemoteAsset:  sha256:a03a745cc73b4abac4ad1a67e713b9d947d59cb8d62dba0b8d43f8bf44d3bcda
Source0:        https://codeload.github.com/patrodyne/hisrc-basicjaxb/tar.gz/refs/tags/%{version}#/hisrc-basicjaxb-%{version}.tar.gz
# Use JavaParser 3 to parse JAXB inheritance type references.
Patch2001:      2001-use-javaparser3.patch
# Use JavaBeans for design-time property discovery on EL 6.
Patch2002:      2002-use-jakarta-el-6-in-swixml.patch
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
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper-el)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.hibernate.validator:hibernate-validator:9)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j:2)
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
%pom_xpath_remove pom:build . plugins runtime tools swixml ant
# Use the same EL provider as the rest of the Jakarta EE stack.
%pom_change_dep org.glassfish:jakarta.el jakarta.el:jakarta.el-api:any swixml
%pom_add_dep org.apache.tomcat:tomcat-jasper-el:any:runtime swixml
%pom_change_dep org.hibernate.validator:hibernate-validator ::9 swixml
%pom_add_dep jakarta.validation:jakarta.validation-api:3 swixml
# The sample Swing explorer bundles icons without their license list.
rm -r runtime/src/main/java/org/patrodyne/jvnet/basicjaxb/explore \
    runtime/src/main/resources/org/patrodyne/jvnet/basicjaxb/explore

%files -f .mfiles
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
