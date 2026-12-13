# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jakarta_version 4.0.6

Name:           jaxb-api
Version:        2.3.3
Release:        %autorelease
Summary:        XML binding API for the javax namespace
License:        BSD-3-Clause
URL:            https://github.com/jakartaee/jaxb-api
VCS:            git:https://github.com/jakartaee/jaxb-api.git
#!RemoteAsset:  sha256:27c8f940f86f47cbc4e8e28a47645fde957ee0491ace4389ac4c1943077fa79e
Source0:        https://codeload.github.com/jakartaee/jaxb-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:5480e6be17abb9c26f1f31acdc0ee024c85fd9bdee5bae5b1bf21ffdea5b171a
Source1:        https://codeload.github.com/jakartaee/jaxb-api/tar.gz/refs/tags/%{jakarta_version}#/%{name}-%{jakarta_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The service provider tests install and remove a SecurityManager.
BuildOption(build):  -j -- -Ptest -Djvm=%{_jvmdir}/java-21-openjdk/bin/java

BuildRequires:  java-21-openjdk-headless
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:2.0.6)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)

%description
This API maps Java classes to XML and provides the javax.xml.bind packages
and java.xml.bind module for JAXB 2 applications.

%global javax_version %{version}
%package -n jakarta-xml-bind-api
Version:        %{jakarta_version}
Summary:        XML Binding API for the jakarta.xml.bind namespace

%description -n jakarta-xml-bind-api
Jakarta XML Binding 4 provides Java interfaces and annotations for
mapping Java objects to and from XML in the Jakarta namespace.

%prep
%autosetup -n %{name}-%{javax_version} -a 1
mv %{name}-%{jakarta_version} jakarta
%pom_remove_plugin :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-enforcer-plugin jaxb-api
%pom_remove_plugin :buildnumber-maven-plugin jaxb-api
%pom_xpath_remove pom:Implementation-Build-Id jaxb-api
# Legacy service descriptors are created in target/test-classes at runtime.
# Keep the test providers on the class path and the two API JARs on the
# module path. Use the reactor output and the system Activation module.
%pom_remove_plugin :maven-dependency-plugin jaxb-api-test
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
  <useModulePath>false</useModulePath>' jaxb-api-test
%pom_xpath_replace pom:argLine '
  <argLine>
    -Djava.security.manager=allow
    --module-path ../jaxb-api/target/jakarta.xml.bind-api-${project.version}.jar:%{_javadir}/javax-activation/jakarta.activation-api.jar
    --add-modules java.xml.bind
    --add-reads java.xml.bind=ALL-UNNAMED
  </argLine>' jaxb-api-test
# Include the upstream test profile for Jakarta XML Binding 4 and use
# the matching Jakarta Activation API on its module path.
%pom_xpath_inject '/pom:project/pom:modules' '<module>jakarta</module>'
%pom_remove_plugin :glassfish-copyright-maven-plugin jakarta
%pom_remove_plugin :maven-source-plugin jakarta
%pom_remove_plugin :maven-enforcer-plugin jakarta/api
%pom_remove_plugin :buildnumber-maven-plugin jakarta/api
%pom_xpath_remove pom:Implementation-Build-Id jakarta/api
%pom_xpath_set pom:activation.version 2 jakarta
%pom_add_dep org.junit.jupiter:junit-jupiter-engine::test jakarta/jaxb-api-test
%pom_remove_plugin :maven-dependency-plugin jakarta/jaxb-api-test
%pom_xpath_replace pom:argLine '
  <argLine>
    -Djava.security.manager=allow
    --module-path ../api/target/jakarta.xml.bind-api-${project.version}.jar:%{_javadir}/javax-activation/jakarta.activation-api-2.jar
    --add-modules jakarta.xml.bind
    --add-reads jakarta.xml.bind=ALL-UNNAMED
  </argLine>' jakarta/jaxb-api-test

# JAXB 2.3.3 retains the javax.xml.bind API after the group change.
%mvn_alias jakarta.xml.bind:jakarta.xml.bind-api:*::%{javax_version} javax.xml.bind:jaxb-api
for module in jakarta.xml.bind-api jakarta.xml.bind-api-parent; do
    %mvn_compat_version "jakarta.xml.bind:$module:*::%{jakarta_version}" 4 %{jakarta_version}
    %mvn_package "jakarta.xml.bind:$module:*::%{jakarta_version}" jakarta
done
%mvn_package :jakarta.xml.bind-api-test __noinstall

%files -n jakarta-xml-bind-api -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
