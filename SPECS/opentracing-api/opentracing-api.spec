# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           opentracing-api
Version:        0.33.0
Release:        %autorelease
Summary:        OpenTracing API for Java
License:        Apache-2.0
URL:            https://github.com/opentracing/opentracing-java
VCS:            git:https://github.com/opentracing/opentracing-java.git
#!RemoteAsset:  sha256:2a22e5d9540f969c2ec6343c72720578fdbde7d47e014da25bbbd10320f210fa
Source0:        https://codeload.github.com/opentracing/opentracing-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :opentracing-util
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
OpenTracing defines cross-process tracing interfaces, a no-op tracer and
a provider-independent global tracer registry.

%prep
%autosetup -n opentracing-java-%{version}
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
