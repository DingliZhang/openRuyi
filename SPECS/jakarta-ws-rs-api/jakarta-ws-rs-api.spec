# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 3.0.0

Name:           jakarta-ws-rs-api
Version:        2.1.6
Release:        %autorelease
Summary:        Java API for RESTful web services
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/rest
VCS:            git:https://github.com/jakartaee/rest.git
#!RemoteAsset:  sha256:344314b67a3bd3c4e711e97ab9df77a68069b9e4a6dd4f86032fe9e02fb3317c
Source0:        https://codeload.github.com/jakartaee/rest/tar.gz/refs/tags/%{version}#/rest-%{version}.tar.gz
#!RemoteAsset:  sha256:abfe908617842a5cb4223d89ad322e0514900402ea858526b22e70c5a470fdb1
Source1:        https://codeload.github.com/jakartaee/rest/tar.gz/refs/tags/%{jakarta_version}#/rest-%{jakarta_version}.tar.gz
Source2:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)
# The java.ws.rs module requires java.xml.bind transitively.
Requires:       mvn(jakarta.xml.bind:jakarta.xml.bind-api)

%description
Jakarta RESTful Web Services 2.1 supplies the javax.ws.rs client,
resource, provider and server APIs used by JAX-RS applications.

%global javax_version %{version}

%package -n jakarta-ws-rs-api3
Version:        %{jakarta_version}
Summary:        RESTful web service interfaces for the jakarta.ws.rs namespace

%description -n jakarta-ws-rs-api3
Jakarta RESTful Web Services 3 defines the jakarta.ws.rs interfaces for
building REST clients and server resources in Jakarta EE applications.

%prep
%autosetup -c -a 1
mv rest-%{javax_version} javax
mv rest-%{jakarta_version} jakarta
cp -p %{SOURCE2} pom.xml
%pom_remove_plugin :buildnumber-maven-plugin javax/jaxrs-api jakarta/jaxrs-api
%pom_remove_plugin :maven-source-plugin javax/jaxrs-api jakarta/jaxrs-api
%pom_remove_plugin :maven-javadoc-plugin javax/jaxrs-api jakarta/jaxrs-api
%pom_remove_plugin :maven-jxr-plugin javax/jaxrs-api jakarta/jaxrs-api
%pom_remove_plugin :maven-checkstyle-plugin javax/jaxrs-api jakarta/jaxrs-api
%pom_remove_plugin :glassfish-copyright-maven-plugin javax/jaxrs-api jakarta/jaxrs-api
%pom_xpath_remove pom:Build-Id javax/jaxrs-api jakarta/jaxrs-api

%pom_change_dep jakarta.activation:jakarta.activation-api ::2:provided jakarta/jaxrs-api
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4:provided jakarta/jaxrs-api

# Jersey 2 and 3 use distinct Java namespaces for the same Maven artifact.
%mvn_package :jaxrs-reactor __noinstall
%mvn_alias jakarta.ws.rs:jakarta.ws.rs-api:*::%{javax_version} javax.ws.rs:javax.ws.rs-api
%mvn_compat_version jakarta.ws.rs:jakarta.ws.rs-api:*::%{jakarta_version} 3 %{jakarta_version}
%mvn_package jakarta.ws.rs:jakarta.ws.rs-api:*::%{jakarta_version} jakarta

%files -f .mfiles
%doc javax/README.md
%license javax/LICENSE.md javax/NOTICE.md

%files -n jakarta-ws-rs-api3 -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%changelog
%autochangelog
