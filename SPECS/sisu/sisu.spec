# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           sisu
Version:        1.0.0
Release:        %autorelease
Summary:        JSR 330 injection and Plexus integration
License:        EPL-2.0
URL:            https://eclipse.org/sisu/
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:c12185c06a2aa1a2097e953c5b4273523eba9aae7e4d6060c86cc1be9af096b3
Source0:        %{fedora_source}/sisu.tar.zst/sha512/0a75d5be790294f4b08262ddafbf3228885d9999f5f2d5d533b5d8015a6105e950afc3a78a01059efab0da21179e3a881a388273630eeab178217b81e2682b75/sisu.tar.zst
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
%autosetup -n downstream/sisu -p1

%pom_disable_module org.eclipse.sisu.inject.extender
%pom_disable_module org.eclipse.sisu.plexus.extender
%pom_remove_dep :junit-bom
%pom_change_dep :plexus-utils :::provided org.eclipse.sisu.plexus
%pom_remove_plugin -r :bnd-maven-plugin
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :spotless-maven-plugin
%pom_remove_plugin -r :maven-invoker-plugin
%pom_xpath_remove "pom:extensions/pom:extension[pom:groupId='eu.maveniverse.maven.njord']"
%mvn_alias :org.eclipse.sisu.plexus org.sonatype.sisu:sisu-inject-plexus org.codehaus.plexus:plexus-container-default

%if %{with bootstrap}
%pom_remove_dep -r com.google.inject.extensions:guice-assistedinject
%pom_xpath_remove -rf "pom:execution[starts-with(pom:id, 'guice')]"
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:executions" org.eclipse.sisu.inject
%pom_xpath_remove pom:classpathDependencyExcludes org.eclipse.sisu.inject
%pom_remove_dep -r org.apache.felix:org.apache.felix.framework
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
