# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx
Version:        5.2.5
Release:        %autorelease
Summary:        Asynchronous application toolkit for the JVM
License:        Apache-2.0 OR EPL-2.0
URL:            https://github.com/eclipse-vertx/vert.x
VCS:            git:https://github.com/eclipse-vertx/vert.x.git
#!RemoteAsset:  sha256:e00421a181dc83e56b8a1e357899dd7a37a08df0f27c222a7c8d58d8b042867d
Source0:        https://codeload.github.com/eclipse-vertx/vert.x/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec-classes-quic)
BuildRequires:  mvn(io.netty:netty-codec-haproxy)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-codec-http3)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-resolver)
BuildRequires:  mvn(io.netty:netty-resolver-dns)
BuildRequires:  mvn(io.netty:netty-tcnative-classes)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-classes-io_uring)
BuildRequires:  mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires:  mvn(io.vertx:vertx-codegen-api)
BuildRequires:  mvn(io.vertx:vertx-codegen-json)
BuildRequires:  mvn(io.vertx:vertx-codegen::processor:)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen-api)
BuildRequires:  mvn(io.vertx:vertx-docgen-processor::processor:)
BuildRequires:  mvn(io.vertx:vertx5-parent:pom:)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(tools.jackson.core:jackson-core)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)

%description
Vert.x Core provides the event loop, asynchronous networking,
filesystem access, JSON codecs and event bus used by Vert.x applications.

%prep
%autosetup -n vert.x-%{version}
# The Java 21 multi-release classes are built by the core module itself.
%pom_xpath_remove "pom:profile[pom:id='Java21']/pom:modules"
# The compiler plugin already patches the base module for multi-release output.
%pom_xpath_remove "pom:execution[pom:id='Java21']/pom:configuration/pom:compilerArgs" vertx-core
%pom_remove_plugin :maven-dependency-plugin vertx-core-logging
%pom_remove_plugin :exec-maven-plugin vertx-core-logging
%pom_remove_plugin :maven-failsafe-plugin vertx-core
%pom_xpath_remove "pom:execution[pom:id='test-service-helper' or pom:id='copy-service-helper']" vertx-core
# Netty provides the QUIC Java classes and HTTP/3 API. Its optional native
# transport needs quiche and BoringSSL, which are not in the distribution.
%pom_xpath_remove "/pom:project/pom:dependencies/pom:dependency[pom:artifactId='netty-codec-native-quic' and pom:optional='true']" vertx-core
%pom_change_dep -r org.slf4j:slf4j-api ::2

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
