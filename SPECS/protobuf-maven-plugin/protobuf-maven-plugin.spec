# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           protobuf-maven-plugin
Version:        0.6.1
Release:        %autorelease
Summary:        Maven plugin for Protocol Buffers code generation
License:        Apache-2.0
URL:            https://www.xolstice.org/protobuf-maven-plugin/
VCS:            git:https://github.com/xolstice/protobuf-maven-plugin.git
#!RemoteAsset:  sha256:7dc563edc04200455ad30265b5e633c77d0698756385b9cd937c5a59158b7fb7
Source0:        https://codeload.github.com/xolstice/protobuf-maven-plugin/tar.gz/refs/tags/protobuf-maven-plugin-%{version}#/protobuf-maven-plugin-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Djava.sdk.version=8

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

%description
This Maven plugin invokes protoc to generate language bindings from
Protocol Buffers schemas.

%prep
%autosetup -n protobuf-maven-plugin-protobuf-maven-plugin-%{version}

# Use the installed JDK instead of a configured Maven toolchain.
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :maven-enforcer-plugin
# These release checks look up newer artifacts in the remote repositories.
%pom_remove_plugin org.codehaus.mojo:versions-maven-plugin
# The verify-time tree execution prints dependencies for release diagnostics.
%pom_remove_plugin :maven-dependency-plugin

%check
jar tf target/%{name}-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents
grep -Fx 'META-INF/plexus/components.xml' plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
