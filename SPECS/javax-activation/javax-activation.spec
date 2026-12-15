# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 2.1.4

Name:           javax-activation
Version:        1.2.2
Release:        %autorelease
Summary:        JavaBeans Activation Framework for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaf-api
VCS:            git:https://github.com/jakartaee/jaf-api.git
#!RemoteAsset:  sha256:6d2322271bf6fb00d5505317973b8797064d72390c1389906b72fc8a21636a01
Source0:        https://codeload.github.com/jakartaee/jaf-api/tar.gz/refs/tags/%{version}#/jaf-api-%{version}.tar.gz
#!RemoteAsset:  sha256:41f4c7dbe5d04823bb53c6ed2e1bfb5e42d43b61e57593a397aae46c8f39f022
Source1:        https://codeload.github.com/jakartaee/jaf-api/tar.gz/refs/tags/%{jakarta_version}#/jaf-api-%{jakarta_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmain.basedir=$PWD
BuildOption(build):  -DskipSBOM

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)
BuildRequires:  mvn(org.glassfish.hk2:osgiversion-maven-plugin)

%description
JavaBeans Activation Framework discovers MIME types and supplies data
handlers for JavaMail and other javax applications.

%package api
Summary:        JavaBeans Activation Framework API

%description api
The separately published javax.activation API classes.

%global javax_version %{version}

%package -n jakarta-activation-api
Version:        %{jakarta_version}
Summary:        Jakarta Activation API for the jakarta.activation namespace

%description -n jakarta-activation-api
Jakarta Activation 2 provides MIME type and data handler interfaces
for applications using Jakarta Mail and Jakarta XML Binding.

%prep
%autosetup -n jaf-api-%{javax_version} -a 1
mv jaf-api-%{jakarta_version} jakarta
%pom_remove_plugin :directory-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin activation

# Build the API from the same tree as the implementation. The API module
# excludes com.sun.activation from its JAR, as in the upstream build.
%pom_remove_plugin :maven-dependency-plugin activationapi
%pom_remove_plugin :maven-compiler-plugin activationapi
mkdir -p activationapi/src/main
cp -a activation/src/main/java activationapi/src/main/

# Build both API namespaces together. Only 1.2 has the legacy aliases.
%pom_xpath_inject '/pom:project/pom:modules' '<module>jakarta/api</module>'
%pom_remove_plugin :maven-enforcer-plugin jakarta/api
%pom_remove_plugin :buildnumber-maven-plugin jakarta/api
%pom_xpath_remove pom:Implementation-Build-Id jakarta/api
%pom_remove_plugin :maven-source-plugin jakarta/api
%pom_remove_plugin :maven-javadoc-plugin jakarta/api
%pom_remove_plugin :glassfish-copyright-maven-plugin jakarta/api

# The 1.2 release line still exports javax.activation under the new group.
%mvn_alias com.sun.activation:jakarta.activation com.sun.activation:javax.activation
%mvn_alias jakarta.activation:jakarta.activation-api:*::%{javax_version} javax.activation:javax.activation-api
%mvn_file com.sun.activation:jakarta.activation %{name}/jakarta.activation %{name}/javax.activation
%mvn_file jakarta.activation:jakarta.activation-api:*::%{javax_version} %{name}/jakarta.activation-api %{name}/javax.activation-api
%mvn_package com.sun.activation:demo __noinstall
%mvn_package jakarta.activation:jakarta.activation-api:*::%{javax_version} api

%mvn_compat_version jakarta.activation:jakarta.activation-api:*::%{jakarta_version} 2 %{jakarta_version}
%mvn_package jakarta.activation:jakarta.activation-api:*::%{jakarta_version} jakarta

%files -n jakarta-activation-api -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%files api -f .mfiles-api
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
