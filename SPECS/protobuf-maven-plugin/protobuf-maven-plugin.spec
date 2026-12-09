# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the Maven plugin and Plexus metadata generators.
%bcond bootstrap 1

Name:           protobuf-maven-plugin
Version:        0.6.1
Release:        %autorelease
Summary:        Xolstice Maven plugin for Protocol Buffers code generation
License:        Apache-2.0
URL:            https://www.xolstice.org/protobuf-maven-plugin/
VCS:            git:https://github.com/xolstice/protobuf-maven-plugin.git
#!RemoteAsset:  sha256:7dc563edc04200455ad30265b5e633c77d0698756385b9cd937c5a59158b7fb7
Source0:        https://github.com/xolstice/protobuf-maven-plugin/archive/refs/tags/%{name}-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
%endif

%description
The Xolstice Protobuf Maven plugin invokes protoc to generate Java
classes and other artifacts requested by Maven projects.

%prep
%autosetup -n %{name}-%{name}-%{version}

# Use the RPM build JDK and omit the upstream release checks.
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-invoker-plugin

%build
%mvn_build -j -f -- -Djava.sdk.version=8

%install
%mvn_install

%check
jar tf target/%{name}-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
