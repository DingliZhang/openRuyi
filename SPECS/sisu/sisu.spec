# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1

Name:           sisu
Version:        1.1.2
Release:        %autorelease
Summary:        JSR 330 injection and Plexus integration
License:        EPL-2.0
URL:            https://eclipse.org/sisu/
VCS:            git:https://github.com/eclipse-sisu/sisu-project.git
#!RemoteAsset:  sha256:cd0faf165f6b5fcbd7b7c4d91fa4d9da53a7e7075a96a279ecc688896357bdce
Source0:        https://codeload.github.com/eclipse-sisu/sisu-project/tar.gz/refs/tags/releases/%{version}#/sisu-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject.extensions:guice-servlet)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.enterprise:cdi-api:2)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.codehaus.plexus:plexus-build-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif

%description
JSR 330 injection and Plexus integration.

%prep
%autosetup -n sisu-project-releases-%{version}

%pom_disable_module org.eclipse.sisu.inject.extender
%pom_disable_module org.eclipse.sisu.plexus.extender
# The Maven runtime uses only the injection and Plexus libraries.
%pom_disable_module org.eclipse.sisu.mojos
%if %{without bootstrap}
# Use the packaged javax APIs and OSGi Core in the two library modules.
%pom_change_dep -r javax.enterprise:cdi-api javax.enterprise:cdi-api:2
%pom_change_dep -r javax.servlet:servlet-api javax.servlet:javax.servlet-api:any
%pom_change_dep -r org.osgi:osgi.core org.osgi:org.osgi.core:any
%endif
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

# Do not download old Guice versions for the upstream compatibility tests.
%pom_xpath_remove -rf "pom:execution[starts-with(pom:id, 'guice')]"
%pom_xpath_remove -rf "pom:dependency[pom:scope='test']"

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt license-header-epl2.txt

%changelog
%autochangelog
