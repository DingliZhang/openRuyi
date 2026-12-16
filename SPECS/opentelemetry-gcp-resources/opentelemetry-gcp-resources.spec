# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.37.0

Name:           opentelemetry-gcp-resources
Version:        %{upstream_version}~alpha
Release:        %autorelease
Summary:        Google Cloud resource provider for OpenTelemetry Java
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-java-contrib
VCS:            git:https://github.com/open-telemetry/opentelemetry-java-contrib.git
#!RemoteAsset:  sha256:56c9b2a48a2bacf10814009752fb6ad669b2cc9ccd2e5f673285d52029251978
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-java-contrib/tar.gz/refs/tags/v%{upstream_version}#/%{name}-%{upstream_version}.tar.gz
#!RemoteAsset:  sha256:55238e485262f3f5ced894ff78f1acf696f814a0e4cdebe84ad6ad3fd7b88ca0
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/contrib/opentelemetry-gcp-resources/1.37.0-alpha/opentelemetry-gcp-resources-1.37.0-alpha.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.google.cloud.opentelemetry:detector-resources-support)
BuildRequires:  mvn(io.opentelemetry.semconv:opentelemetry-semconv)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi)

%description
This resource provider identifies the Google Cloud environment for the
OpenTelemetry SDK and populates attributes for telemetry export.

%prep
%autosetup -n opentelemetry-java-contrib-%{upstream_version}
cp -p %{SOURCE1} ./pom.xml
mv gcp-resources/src .
%pom_xpath_set "pom:dependencies/pom:dependency/pom:scope[.='runtime']" compile
%pom_add_dep io.opentelemetry:opentelemetry-sdk-extension-autoconfigure-spi:any:provided

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
