# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-ws-rs-api
Version:        2.1.6
Release:        %autorelease
Summary:        Java API for RESTful web services
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/rest
VCS:            git:https://github.com/jakartaee/rest.git
#!RemoteAsset:  sha256:344314b67a3bd3c4e711e97ab9df77a68069b9e4a6dd4f86032fe9e02fb3317c
Source0:        https://codeload.github.com/jakartaee/rest/tar.gz/refs/tags/%{version}#/rest-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -f jaxrs-api/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.glassfish.build:spec-version-maven-plugin)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.mockito:mockito-core)
# The java.ws.rs module requires java.xml.bind transitively.
Requires:       mvn(jakarta.xml.bind:jakarta.xml.bind-api)

%description
Jakarta RESTful Web Services 2.1 supplies the javax.ws.rs client,
resource, provider and server APIs used by JAX-RS applications.

%prep
%autosetup -n rest-%{version}
%pom_remove_plugin :buildnumber-maven-plugin jaxrs-api
%pom_remove_plugin :maven-source-plugin jaxrs-api
%pom_remove_plugin :maven-javadoc-plugin jaxrs-api
%pom_remove_plugin :maven-jxr-plugin jaxrs-api
%pom_remove_plugin :maven-checkstyle-plugin jaxrs-api
%pom_remove_plugin :glassfish-copyright-maven-plugin jaxrs-api
%pom_xpath_remove pom:Build-Id jaxrs-api

# JAXB brings the complete Activation module for tests. Keep the
# standalone API on the compile path only to avoid two copies of it.
%pom_xpath_inject 'pom:profile[pom:id="jdk11+"]/pom:build/pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
  <classpathDependencyExcludes>
    <classpathDependencyExclude>jakarta.activation:jakarta.activation-api</classpathDependencyExclude>
  </classpathDependencyExcludes>' jaxrs-api

# The coordinates changed before the javax.ws.rs namespace did.
%mvn_alias jakarta.ws.rs:jakarta.ws.rs-api javax.ws.rs:javax.ws.rs-api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
