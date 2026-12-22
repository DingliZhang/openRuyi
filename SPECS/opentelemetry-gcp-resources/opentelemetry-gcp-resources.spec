# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.63.0

Name:           opentelemetry-gcp-resources
Version:        %{upstream_version}~alpha
Release:        %autorelease
Summary:        Google Cloud resource provider for OpenTelemetry Java
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-java-contrib
VCS:            git:https://github.com/open-telemetry/opentelemetry-java-contrib.git
#!RemoteAsset:  sha256:15f1584a375d0aed2ee57af603d05a5f8f9a303d3baea6f5b224cd7a66b22222
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-java-contrib/tar.gz/refs/tags/v%{upstream_version}#/%{name}-%{upstream_version}.tar.gz
#!RemoteAsset:  sha256:5781a32a7f9d9d58b942e20cc492a9ff6e9f0a5c6d19f67a97aa3d3f35fde263
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/contrib/opentelemetry-gcp-resources/1.63.0-alpha/opentelemetry-gcp-resources-1.63.0-alpha.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api-incubator)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi)

%description
This resource provider identifies the Google Cloud environment for the
OpenTelemetry SDK and populates attributes for telemetry export.

%prep
%autosetup -n opentelemetry-java-contrib-%{upstream_version}
cp -p %{SOURCE1} ./pom.xml
mv gcp-resources/src .
%pom_add_dep com.google.code.findbugs:jsr305:any:provided
%pom_xpath_set "pom:dependencies/pom:dependency/pom:scope[.='runtime']" compile
%pom_add_dep io.opentelemetry:opentelemetry-api-incubator:any:provided
%pom_add_dep io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi:any:provided

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
