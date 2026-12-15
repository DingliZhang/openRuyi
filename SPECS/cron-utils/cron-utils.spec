# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           cron-utils
Version:        9.2.1
Release:        %autorelease
Summary:        Cron expression parser and scheduler utilities for Java
License:        Apache-2.0
URL:            https://github.com/jmrozanec/cron-utils
VCS:            git:https://github.com/jmrozanec/cron-utils.git
#!RemoteAsset:  sha256:c76ecc935981d5c2e0e4f18e7f6402ed936369bb216e95adeee0b2135e9190fd
Source0:        https://codeload.github.com/jmrozanec/cron-utils/tar.gz/refs/tags/%{version}#/cron-utils-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Cron Utils parses, validates and translates cron expressions and
computes previous and next execution times for different cron dialects.

%prep
%autosetup
# The main sources implement the validation API without an EL provider.
%pom_remove_dep javax.el:javax.el-api
%pom_remove_dep org.glassfish:jakarta.el
%pom_remove_dep org.projectlombok:lombok
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_remove_plugin :clirr-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
