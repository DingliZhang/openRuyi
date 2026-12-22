# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rxjava
Version:        3.1.12
Release:        %autorelease
Summary:        Reactive extensions for Java
License:        Apache-2.0
URL:            https://github.com/ReactiveX/RxJava
VCS:            git:https://github.com/ReactiveX/RxJava.git
#!RemoteAsset:  sha256:19198fdd0fc24a5c8ccf127f53f3ee98c8f50065042c4666c98e8f8ae5c9dbb1
Source0:        https://codeload.github.com/ReactiveX/RxJava/tar.gz/refs/tags/v%{version}#/RxJava-%{version}.tar.gz
#!RemoteAsset:  sha256:72126bafb80a12c7b558524d091923e69612383c4741acb7e00c35c9b0546b34
Source1:        https://maven.aliyun.com/repository/central/io/reactivex/rxjava3/rxjava/%{version}/rxjava-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.reactivestreams:reactive-streams)

%description
RxJava provides asynchronous event processing with observables and
backpressure-aware streams. This release exposes the io.reactivex.rxjava3
API.

%prep
%autosetup -n RxJava-%{version}
cp -p %{SOURCE1} pom.xml
# The Hadoop timeline service uses the original RxJava 1 file path.
%mvn_file io.reactivex.rxjava3:rxjava rxjava3/rxjava

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
