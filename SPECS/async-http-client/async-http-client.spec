# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           async-http-client
Version:        3.0.15
Release:        %autorelease
Summary:        Asynchronous HTTP client for Java
License:        Apache-2.0
URL:            https://github.com/AsyncHttpClient/async-http-client
VCS:            git:https://github.com/AsyncHttpClient/async-http-client.git
#!RemoteAsset:  sha256:b8c05f89e4c2559484a35678cdb7ae8d6b10d9485f0bb9c803132d550978a191
Source0:        https://codeload.github.com/AsyncHttpClient/async-http-client/tar.gz/refs/tags/async-http-client-project-%{version}#/async-http-client-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.aayushatharva.brotli4j:brotli4j)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec-base)
BuildRequires:  mvn(io.netty:netty-codec-compression)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-codec-http2)
BuildRequires:  mvn(io.netty:netty-codec-socks)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-resolver-dns)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-classes-io_uring)
BuildRequires:  mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.junit:junit-bom:pom:6.1.3)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
AsyncHttpClient uses Netty for non-blocking HTTP and WebSocket requests.
It supports connection pooling, proxies, TLS and Reactive Streams for
request and response bodies.

%prep
%autosetup -n async-http-client-async-http-client-project-%{version}
# The upstream compiler runs Error Prone and NullAway as release checks.
%pom_xpath_remove pom:annotationProcessorPaths
%pom_xpath_remove pom:compilerArgs
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :revapi-maven-plugin
# Netty and Brotli4j supply their native libraries for the build architecture.
%pom_xpath_remove "pom:dependency[pom:groupId='com.aayushatharva.brotli4j' and starts-with(pom:artifactId,'native-')]"
for transport in epoll kqueue io_uring; do
    %pom_xpath_remove "pom:dependency[pom:artifactId='netty-transport-native-$transport']"
    %pom_add_dep "io.netty:netty-transport-classes-$transport"
done

%files -f .mfiles
%doc README.md
%license LICENSE LICENSES/

%changelog
%autochangelog
