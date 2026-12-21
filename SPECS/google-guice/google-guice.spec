# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is required to bring up the regular Maven build environment.
%bcond bootstrap 1

Name:           google-guice
Version:        6.0.0
Release:        %autorelease
Summary:        Dependency injection framework for Java
License:        Apache-2.0
URL:            https://github.com/google/guice
VCS:            git:https://github.com/google/guice.git
#!RemoteAsset:  sha256:1f7b91a7c27ac7d21b1169c3802ef8f482c2aa39122655ddc4772454d55b46d5
Source0:        https://codeload.github.com/google/guice/tar.gz/refs/tags/%{version}#/guice-%{version}.tar.gz
BuildArch:      noarch

# Guice 6 implements both provider interfaces. Guice 7 drops javax.inject.
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(aopalliance:aopalliance)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
%endif

%description
Dependency injection framework for Java.

%prep
%autosetup -n guice-%{version}

# Build the core injection framework and use the system ASM library.
%pom_disable_module extensions
%pom_xpath_remove "pom:profile[pom:id='guice.with.jarjar']" core
%pom_remove_plugin :animal-sniffer-maven-plugin core
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_parent
%pom_add_dep com.google.code.findbugs:jsr305 core
%mvn_alias :guice :::classes:
%mvn_file :guice google-guice/guice-classes google-guice/guice

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license COPYING

%changelog
%autochangelog
