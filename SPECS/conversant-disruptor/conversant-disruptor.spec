# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           conversant-disruptor
Version:        1.2.21
Release:        %autorelease
Summary:        Concurrent queues and synchronization primitives from Conversant
License:        Apache-2.0
URL:            https://github.com/conversant/disruptor
VCS:            git:https://github.com/conversant/disruptor.git
#!RemoteAsset:  sha256:3f8ee921e86ba4465cf0909e798f57947cd5be45953cf9e144dea93fc96e3797
Source0:        https://codeload.github.com/conversant/disruptor/tar.gz/refs/tags/%{version}#/disruptor-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Conversant supplies bounded concurrent queues, stacks and locks. Log4j uses
its blocking queue to implement the configurable wait strategies available
to asynchronous appenders.

%prep
%autosetup -n disruptor-%{version}
# com.lmax:disruptor installs a different library under the same artifact name.
%mvn_file com.conversantmedia:disruptor %{name}

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
