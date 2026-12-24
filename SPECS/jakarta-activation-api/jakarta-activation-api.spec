# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-activation-api
Version:        2.1.4
Release:        %autorelease
Summary:        Jakarta Activation API for the jakarta.activation namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaf-api
VCS:            git:https://github.com/jakartaee/jaf-api.git
#!RemoteAsset:  sha256:41f4c7dbe5d04823bb53c6ed2e1bfb5e42d43b61e57593a397aae46c8f39f022
Source0:        https://codeload.github.com/jakartaee/jaf-api/tar.gz/refs/tags/%{version}#/jaf-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml
BuildOption(build):  -Dmain.basedir=$PWD
BuildOption(build):  -DskipSBOM

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
Jakarta Activation 2 provides MIME type and data handler interfaces
for applications using Jakarta Mail and Jakarta XML Binding.

%prep
%autosetup -n jaf-api-%{version}
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :buildnumber-maven-plugin api
%pom_xpath_remove pom:Implementation-Build-Id api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%mvn_compat_version jakarta.activation:jakarta.activation-api 2 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
