# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           modulemaker-maven-plugin
Version:        1.11
Release:        %autorelease
Summary:        Maven plugin for generating Java module descriptors
License:        Apache-2.0
URL:            https://github.com/raphw/modulemaker-maven-plugin
VCS:            git:https://github.com/raphw/modulemaker-maven-plugin.git
#!RemoteAsset:  sha256:62f6bbef4fb7c0084d455a582016b11ab839996537706c98c44367911fc56d4e
Source0:        https://codeload.github.com/raphw/modulemaker-maven-plugin/tar.gz/refs/tags/%{name}-%{version}#/modulemaker-maven-plugin-modulemaker-maven-plugin-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
Module Maker generates module-info.class files and can inject a module
descriptor into an ordinary or multi-release JAR.

%prep
%autosetup -n %{name}-%{name}-%{version}

# Build the published plugin goals without the release and signing plugins.
%pom_xpath_remove pom:project/pom:build
%pom_xpath_remove pom:project/pom:profiles
install -Dpm 0644 %{SOURCE1} src/main/resources/META-INF/LICENSE

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
