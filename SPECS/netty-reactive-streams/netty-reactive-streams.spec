# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netty-reactive-streams
Version:        2.0.20
Release:        %autorelease
Summary:        Reactive Streams adapters for Netty channels
License:        Apache-2.0
URL:            https://github.com/playframework/netty-reactive-streams
VCS:            git:https://github.com/playframework/netty-reactive-streams.git
#!RemoteAsset:  sha256:2ef1b5823226deb67ae057562cc0659723135cbbed39ef691fc91b0a637914d0
Source0:        https://codeload.github.com/playframework/netty-reactive-streams/tar.gz/refs/tags/netty-reactive-streams-parent-%{version}#/netty-reactive-streams-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)

%description
Netty Reactive Streams provides publishers and subscribers that pass
messages through Netty channels and support streaming HTTP bodies.

%prep
%autosetup -n netty-reactive-streams-netty-reactive-streams-parent-%{version}
%pom_xpath_remove pom:profiles
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_dep org.reactivestreams:reactive-streams-tck netty-reactive-streams netty-reactive-streams-http
%pom_remove_dep org.testng:testng netty-reactive-streams netty-reactive-streams-http
%pom_remove_dep :akka-stream_2.12 netty-reactive-streams-http
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='test']"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
