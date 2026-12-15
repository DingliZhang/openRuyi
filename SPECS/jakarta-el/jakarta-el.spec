# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global javax_version 3.0.3

Name:           jakarta-el
Version:        6.0.1
Release:        %autorelease
Summary:        Jakarta Expression Language API
License:        Apache-2.0 AND (EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0))
URL:            https://jakarta.ee/specifications/expression-language/
VCS:            git:https://github.com/jakartaee/expression-language.git
#!RemoteAsset:  sha256:6fd3f233187ec9192553bb3ce43692b53b0513eb4d6f469933fd1dc09166ecd1
Source0:        https://codeload.github.com/jakartaee/expression-language/tar.gz/refs/tags/%{version}-RELEASE-api#/expression-language-%{version}-RELEASE-api.tar.gz
#!RemoteAsset:  sha256:2c23aec7be150c786a83b53d0bb29b712dd6d9fa37d23d867a19c9c3dbda0f60
Source1:        https://codeload.github.com/jakartaee/expression-language/tar.gz/refs/tags/%{javax_version}-RELEASE#/expression-language-%{javax_version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)

%description
Jakarta Expression Language provides the APIs for resolving and evaluating
expressions over Java objects, collections and application variables.

%global jakarta_version %{version}

%package -n javax-el
Version:        %{javax_version}
Summary:        Expression Language API for the javax namespace

%description -n javax-el
The Expression Language API for applications using javax.el.

%prep
%autosetup -n expression-language-%{jakarta_version}-RELEASE-api -a 1
mv expression-language-%{javax_version}-RELEASE javax
%pom_disable_module spec
%pom_xpath_inject pom:project/pom:modules '<module>javax/api</module>'
%pom_remove_plugin :maven-enforcer-plugin . api
%pom_remove_plugin :glassfish-copyright-maven-plugin api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api

%pom_remove_plugin :maven-source-plugin javax/api
%pom_remove_plugin :maven-javadoc-plugin javax/api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 javax/api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 javax/api
%pom_remove_plugin :maven-enforcer-plugin javax/api
%pom_remove_plugin :maven-gpg-plugin javax/api
%mvn_package :el-parent __noinstall
%mvn_compat_version jakarta.el:jakarta.el-api:*::%{javax_version} 3
%mvn_alias jakarta.el:jakarta.el-api:*::%{javax_version} javax.el:javax.el-api
%mvn_package jakarta.el:jakarta.el-api:*::%{javax_version} javax

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%files -n javax-el -f .mfiles-javax
%doc javax/README.md
%license javax/LICENSE.md javax/NOTICE.md

%changelog
%autochangelog
