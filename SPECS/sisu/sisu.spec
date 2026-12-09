# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1

Name:           sisu
Version:        1.0.0
Release:        %autorelease
Summary:        JSR 330 injection and Plexus integration
License:        EPL-2.0
URL:            https://eclipse.org/sisu/
#!RemoteAsset:  sha256:1a24445d175e58327a3fcec70828684c2de87cf3fc0ef51cf60168cf9d31c523
Source0:        https://github.com/eclipse-sisu/sisu-project/archive/refs/tags/releases/%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.enterprise:cdi-api)
BuildRequires:  mvn(javax.servlet:servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-build-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.osgi:osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-nop)
BuildRequires:  mvn(org.testng:testng)
%endif

%description
JSR 330 injection and Plexus integration.

%prep
%autosetup -n sisu-project-releases-%{version} -p1

%pom_disable_module org.eclipse.sisu.inject.extender
%pom_disable_module org.eclipse.sisu.plexus.extender
# The Maven runtime uses only the injection and Plexus libraries.
%pom_disable_module org.eclipse.sisu.mojos
%pom_remove_dep :junit-bom
%pom_change_dep :plexus-utils :::provided org.eclipse.sisu.plexus
%pom_remove_plugin -r :bnd-maven-plugin
%pom_remove_plugin -rf :maven-clean-plugin
%pom_xpath_remove -rf pom:manifestFile
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :maven-invoker-plugin
%pom_xpath_remove "pom:extensions/pom:extension[pom:groupId='eu.maveniverse.maven.njord']"
%mvn_alias :org.eclipse.sisu.plexus org.sonatype.sisu:sisu-inject-plexus org.codehaus.plexus:plexus-container-default

%if %{with bootstrap}
%pom_remove_dep -r com.google.inject.extensions:guice-assistedinject
%pom_xpath_remove -rf "pom:execution[starts-with(pom:id, 'guice')]"
%pom_xpath_remove -r "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:executions"
%pom_xpath_remove -r pom:classpathDependencyExcludes
# Guice 5 reports invalid deferred bindings as a provision error.
sed -i -e 's/catch (final NoClassDefFoundError e)/catch (final NoClassDefFoundError | ProvisionException e)/' \
    -e 's/Expected NoClassDefFoundError/Expected a deferred binding error/' \
    org.eclipse.sisu.plexus/src/test/java/org/eclipse/sisu/plexus/PlexusRequirementTest.java
%pom_remove_dep -r org.apache.felix:org.apache.felix.framework
%pom_remove_dep -r org.springframework.boot:spring-boot-test
rm org.eclipse.sisu.plexus/src/test/java/org/eclipse/sisu/plexus/PlexusStrictClasspathScanningTest.java
find . -type f -path '*/src/test/java/*.java' \
    -exec grep -Eq 'com\.google\.inject\.assistedinject|org\.apache\.felix' {} \; -delete
%endif

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt license-header-epl2.txt

%changelog
%autochangelog
