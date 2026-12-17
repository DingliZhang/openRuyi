# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx
Version:        4.5.25
Release:        %autorelease
Summary:        Asynchronous application toolkit for the JVM
License:        Apache-2.0 OR EPL-2.0
URL:            https://github.com/eclipse-vertx/vert.x
VCS:            git:https://github.com/eclipse-vertx/vert.x.git
#!RemoteAsset:  sha256:bd7b52de6d7ab4e9d448d6df60d141c8c13c82e88463e6a46118372d43106240
Source0:        https://codeload.github.com/eclipse-vertx/vert.x/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec-haproxy)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-resolver)
BuildRequires:  mvn(io.netty:netty-resolver-dns)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll)
BuildRequires:  mvn(io.vertx:vertx-codegen)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen)
BuildRequires:  mvn(io.vertx:vertx-parent:pom:)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Vert.x Core provides the event loop, asynchronous networking,
filesystem access, JSON codecs and event bus used by Vert.x applications.

%prep
%autosetup -n vert.x-%{version}
# Source releases include the converter classes under src/main/generated.
%pom_remove_plugin :maven-processor-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_xpath_remove "pom:execution[pom:id='test-service-helper' or pom:id='copy-service-helper' or pom:id='add-test-source']"
# Linux builds use the portable Java API to compile the kqueue transport.
%pom_change_dep :netty-transport-native-kqueue io.netty:netty-transport-classes-kqueue
%mvn_package :vertx-core:jar:native-image: __default

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
