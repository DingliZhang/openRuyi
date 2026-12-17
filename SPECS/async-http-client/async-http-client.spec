# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           async-http-client
Version:        2.12.4
Release:        %autorelease
Summary:        Asynchronous HTTP client for Java
License:        Apache-2.0
URL:            https://github.com/AsyncHttpClient/async-http-client
VCS:            git:https://github.com/AsyncHttpClient/async-http-client.git
#!RemoteAsset:  sha256:4a3cc955acb0f83504132ddf0a8ae1825ffc246e348dc706e7c21b624c459f0c
Source0:        https://codeload.github.com/AsyncHttpClient/async-http-client/tar.gz/refs/tags/async-http-client-project-%{version}#/async-http-client-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(com.typesafe.netty:netty-reactive-streams)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-codec-socks)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
AsyncHttpClient uses Netty for non-blocking HTTP and WebSocket requests.
It supports connection pooling, proxies, TLS and Reactive Streams for
request and response bodies.

%prep
%autosetup -n async-http-client-async-http-client-project-%{version}
%pom_disable_module extras
%pom_xpath_remove pom:build/pom:extensions
%pom_disable_module example
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" . client
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" client
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :flatten-maven-plugin bom

# The Netty Java transport APIs are separate from the platform-specific
# native libraries. The distribution Netty package supplies Linux epoll.
%pom_xpath_remove "pom:dependency[pom:classifier]/pom:classifier" . client
%pom_xpath_set "pom:dependency/pom:artifactId[.='netty-transport-native-epoll']" netty-transport-classes-epoll . client
%pom_xpath_set "pom:dependency/pom:artifactId[.='netty-transport-native-kqueue']" netty-transport-classes-kqueue . client

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
