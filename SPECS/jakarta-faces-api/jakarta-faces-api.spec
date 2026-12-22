# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-faces-api
Version:        4.1.2
Release:        %autorelease
Summary:        Jakarta Faces API for component-based web applications
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/jakartaee/faces
VCS:            git:https://github.com/jakartaee/faces.git
#!RemoteAsset:  sha256:30cfe3bc52864b2a0496d5600c2c95fa546872b6dfc11ff6a3e5eddb37f44cd0
Source0:        https://codeload.github.com/jakartaee/faces/tar.gz/refs/tags/%{version}-RELEASE#/faces-%{version}-RELEASE.tar.gz
#!RemoteAsset:  sha256:9211547ee274e3f7a2019e6cfc62290f46c4c2bb04c20884bf8bccfb3c930c43
Source1:        https://codeload.github.com/eclipse-ee4j/mojarra/tar.gz/refs/tags/%{version}-RELEASE#/mojarra-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.ejb:jakarta.ejb-api)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-el-api)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.websocket:jakarta.websocket-api)
BuildRequires:  mvn(jakarta.websocket:jakarta.websocket-client-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.tomcat:tomcat-servlet-api)

%description
Jakarta Faces defines a component model, an event system, converters and
validation APIs for server-side web user interfaces.

%prep
%autosetup -n faces-%{version}-RELEASE -b 1
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build|/pom:project/pom:profiles' api
# The upstream API build compiles Mojarra and packages only the Jakarta
# namespace. Use the matching source tree instead of a binary dependency.
%pom_remove_dep org.glassfish:jakarta.faces api
cp -a ../mojarra-%{version}-RELEASE/impl/src/main/java api/src/main/
# CDI 5 exposes EL integration only through ELAwareBeanManager. The
# implementation-only adapter targets the removed CDI 4.0 methods.
util=api/src/main/java/com/sun/faces/util
rm "$util"/ELAwareBeanManagerWrapper.java
sed -i 's/return new ELAwareBeanManagerWrapper(beanManager);/throw new IllegalStateException("CDI EL integration is unavailable");/' "$util"/Util.java
cp -p api/src/main/module/module-info.java api/src/main/java/
mkdir -p api/src/main/resources/META-INF
cp -p LICENSE.md NOTICE.md api/src/main/resources/META-INF/
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin api '
  <configuration><includes>
    <include>module-info.*</include>
    <include>jakarta/**</include>
    <include>META-INF/LICENSE.md</include>
    <include>META-INF/NOTICE.md</include>
  </includes></configuration>'
%pom_change_dep jakarta.servlet:jakarta.servlet-api org.apache.tomcat:tomcat-servlet-api:any api
%pom_change_dep jakarta.validation:jakarta.validation-api ::3 api
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 api
%pom_change_dep jakarta.persistence:jakarta.persistence-api ::3 api
%pom_change_dep jakarta.transaction:jakarta.transaction-api ::2 api
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4 api
%pom_add_dep jakarta.inject:jakarta.inject-api:any:provided api

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
