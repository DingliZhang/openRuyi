# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rxjava-extras
Version:        0.8.0.17
Release:        %autorelease
Summary:        Additional operators and utilities for RxJava
License:        Apache-2.0
URL:            https://github.com/davidmoten/rxjava-extras
VCS:            git:https://github.com/davidmoten/rxjava-extras.git
#!RemoteAsset:  sha256:063e1cbf7b83de903d4731803fc9287087baf54d2a5ff2820448058ed24ec2bf
Source0:        https://codeload.github.com/davidmoten/rxjava-extras/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:f50e46a28ea7e23f84304ad9ff1b2a589b24752cb447d9eaede6f5af84f9eace
Source1:        https://maven.aliyun.com/repository/central/com/github/davidmoten/sonatype-parent/0.1/sonatype-parent-0.1.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.esotericsoftware:kryo)
BuildRequires:  mvn(io.reactivex:rxjava)
BuildRequires:  mvn(junit:junit)

%description
RxJava Extras provides reusable operators and schedulers for composing
asynchronous operations, retries and bounded streams.

%prep
%autosetup -n rxjava-extras-%{version}
cp -p %{SOURCE1} parent.xml
%pom_remove_plugin :nexus-staging-maven-plugin parent.xml
%pom_xpath_inject pom:parent '<relativePath>parent.xml</relativePath>'
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-site-plugin
%pom_xpath_set pom:properties/pom:maven.compiler.target 8
# Kryo 5 renamed Input.eof to Input.end.
sed -i "s/input.eof()/input.end()/" src/main/java/com/github/davidmoten/rx/Serialized.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
