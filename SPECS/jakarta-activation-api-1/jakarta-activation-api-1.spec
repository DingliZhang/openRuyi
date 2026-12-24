# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-activation-api-1
Version:        1.2.2
Release:        %autorelease
Summary:        JavaBeans Activation Framework for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaf-api
VCS:            git:https://github.com/jakartaee/jaf-api.git
#!RemoteAsset:  sha256:6d2322271bf6fb00d5505317973b8797064d72390c1389906b72fc8a21636a01
Source0:        https://codeload.github.com/jakartaee/jaf-api/tar.gz/refs/tags/%{version}#/jaf-api-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmain.basedir=$PWD
BuildOption(build):  -DskipSBOM

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.glassfish.hk2:osgiversion-maven-plugin)

%description
The separately published javax.activation API classes for JavaMail
and other applications that use the javax namespace.

%package -n jakarta-activation-1
Summary:        JavaBeans Activation Framework implementation

%description -n jakarta-activation-1
JavaBeans Activation Framework discovers MIME types and supplies data
handlers for JavaMail and other javax applications.

%prep
%autosetup -n jaf-api-%{version}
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

# The 1.2 release line still exports javax.activation under the new group.
%mvn_alias com.sun.activation:jakarta.activation com.sun.activation:javax.activation
%mvn_alias jakarta.activation:jakarta.activation-api javax.activation:javax.activation-api
%mvn_file com.sun.activation:jakarta.activation %{name}/jakarta.activation %{name}/javax.activation
%mvn_file jakarta.activation:jakarta.activation-api %{name}/jakarta.activation-api %{name}/javax.activation-api
%mvn_package com.sun.activation:demo __noinstall
%mvn_package com.sun.activation:jakarta.activation impl

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%files -n jakarta-activation-1 -f .mfiles-impl
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
