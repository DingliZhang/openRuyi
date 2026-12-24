# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rxjava-string
Version:        1.1.1
Release:        %autorelease
Summary:        String processing operators for RxJava
License:        Apache-2.0
URL:            https://github.com/ReactiveX/RxJavaString
VCS:            git:https://github.com/ReactiveX/RxJavaString.git
#!RemoteAsset:  sha256:d410d2158fbb6084330a19373651ca355ae0e9d88af72fba1e91eb8e05356375
Source0:        https://codeload.github.com/ReactiveX/RxJavaString/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:edd29fc35998440c727cfdc91ad65ab2425bda5c19174265870b76ce08138f7a
Source1:        https://maven.aliyun.com/repository/central/io/reactivex/rxjava-string/%{version}/rxjava-string-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.reactivex:rxjava)

%description
These operators split, join and transform asynchronous streams of strings
and convert between character data and byte streams.

%prep
%autosetup -n RxJavaString-%{version}
# The published Gradle POM marks the Java compile dependency as runtime.
cp -p %{SOURCE1} pom.xml
%pom_xpath_set "pom:dependency[pom:artifactId='rxjava']/pom:scope" compile

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
