# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rxnetty
Version:        0.4.20
Release:        %autorelease
Summary:        Reactive network clients and servers for Netty
License:        Apache-2.0
URL:            https://github.com/ReactiveX/RxNetty
VCS:            git:https://github.com/ReactiveX/RxNetty.git
#!RemoteAsset:  sha256:6e0646e7cc2fdefc8160223a112086873a9b4c7e32746b0e5600ada7877d1134
Source0:        https://codeload.github.com/ReactiveX/RxNetty/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:b8404ca0f0396037f7de8cb4e6681e171805a06c6a7396dacfdbd5d9a2f308b4
Source1:        https://maven.aliyun.com/repository/central/io/reactivex/rxnetty/%{version}/rxnetty-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll)
BuildRequires:  mvn(io.reactivex:rxjava)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
RxNetty exposes asynchronous Netty network connections as RxJava
observables. Its HTTP and TCP clients support pooled connections.

%prep
%autosetup -n RxNetty-%{version}
# The published Gradle POM uses runtime scope for compile dependencies.
cp -p %{SOURCE1} pom.xml
cp -a rxnetty/src .
%pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
