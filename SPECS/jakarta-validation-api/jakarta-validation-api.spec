# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-validation-api
Version:        2.0.2
Release:        %autorelease
Summary:        Bean Validation API for Java applications
License:        Apache-2.0
URL:            https://github.com/jakartaee/validation
VCS:            git:https://github.com/jakartaee/validation.git
#!RemoteAsset:  sha256:e30dffe7af09f17b581bbee6de408ab5a61f95456f022bb8e85f58de57799463
Source0:        https://codeload.github.com/jakartaee/validation/tar.gz/refs/tags/%{version}#/validation-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# ValidationTest allocates up to 10 GiB to force soft reference cleanup.
# Bound the forked test heap so the expected allocation failure occurs.
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -DargLine=-Xmx256m

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.testng:testng)

%description
Bean Validation defines constraints for Java objects, method parameters
and return values. This API provides the javax.validation interfaces
and annotations used by Jakarta Bean Validation 2 applications.

%prep
%autosetup -n validation-%{version}
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

# Bean Validation 2 retains the original javax.validation packages.
%mvn_alias jakarta.validation:jakarta.validation-api javax.validation:validation-api

%files -f .mfiles
%doc README.md
%license license.txt NOTICE.md

%changelog
%autochangelog
