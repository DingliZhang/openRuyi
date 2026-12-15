# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The 2.2.0-RELEASE tag follows the update to 2.2.1-SNAPSHOT. Use the
# upstream release commit with the matching API POM.
%global commit  cc3fa9676617c90ae88c403622223f6d1b8225f4

%global javax_version 1.2.5

Name:           jakarta-interceptors
Version:        2.2.0
Release:        %autorelease
Summary:        Jakarta Interceptors API
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://jakarta.ee/specifications/interceptors/
VCS:            git:https://github.com/jakartaee/interceptors.git
#!RemoteAsset:  sha256:b6da4a037eee70e0bf3a10a37312604605c37e891eec7ae865cfc5d1d0d4f8ff
Source0:        https://codeload.github.com/jakartaee/interceptors/tar.gz/%{commit}#/interceptors-%{commit}.tar.gz
#!RemoteAsset:  sha256:d014fef7546d32f8a864f5c149bd8c55b57e078c8eb6a73c642edc74258df305
Source1:        https://codeload.github.com/jakartaee/interceptors/tar.gz/refs/tags/%{javax_version}-RELEASE#/interceptors-%{javax_version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.9)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)

%description
Jakarta Interceptors defines the annotations and invocation context used
to intercept method calls, constructors and lifecycle events.

%global jakarta_version %{version}

%package -n javax-interceptors
Version:        %{javax_version}
Summary:        Interceptors API for the javax namespace

%description -n javax-interceptors
The Interceptors API for applications using javax.interceptor.

%prep
%autosetup -n interceptors-%{commit} -a 1
mv interceptors-%{javax_version}-RELEASE javax
%pom_disable_module spec
%pom_xpath_inject pom:project/pom:modules '<module>javax/api</module>'
%pom_remove_plugin :maven-enforcer-plugin . api
%pom_remove_plugin :maven-source-plugin api
%pom_remove_plugin :maven-javadoc-plugin api

%pom_remove_plugin :maven-source-plugin javax/api
%pom_remove_plugin :maven-javadoc-plugin javax/api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' 8 javax/api
%pom_xpath_set 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' 8 javax/api
# The EJB Timer class appears only in the InvocationContext Javadoc.
%pom_remove_dep jakarta.ejb:jakarta.ejb-api javax/api
%mvn_package :interceptor-api-parent __noinstall
%mvn_compat_version jakarta.interceptor:jakarta.interceptor-api:*::%{javax_version} 1
%mvn_alias jakarta.interceptor:jakarta.interceptor-api:*::%{javax_version} javax.interceptor:javax.interceptor-api
%mvn_package jakarta.interceptor:jakarta.interceptor-api:*::%{javax_version} javax

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%files -n javax-interceptors -f .mfiles-javax
%doc javax/README.md
%license javax/LICENSE.md javax/NOTICE.md

%changelog
%autochangelog
