# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-el-3
Version:        3.0.3
Release:        %autorelease
Summary:        Expression Language API for the javax namespace
License:        Apache-2.0 AND (EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0))
URL:            https://jakarta.ee/specifications/expression-language/
VCS:            git:https://github.com/jakartaee/expression-language.git
#!RemoteAsset:  sha256:2c23aec7be150c786a83b53d0bb29b712dd6d9fa37d23d867a19c9c3dbda0f60
Source0:        https://codeload.github.com/jakartaee/expression-language/tar.gz/refs/tags/%{version}-RELEASE#/expression-language-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  api/pom.xml
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)

%description
The Expression Language API for applications using javax.el.

%prep
%autosetup -n expression-language-%{version}-RELEASE
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 api
%pom_remove_plugin :maven-enforcer-plugin api
%pom_remove_plugin :maven-gpg-plugin api
%mvn_compat_version jakarta.el:jakarta.el-api 3
%mvn_alias jakarta.el:jakarta.el-api javax.el:javax.el-api
# Hive and HBase use this API in their launch class paths.
%mvn_file :jakarta.el-api jakarta-el/jakarta.el-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
