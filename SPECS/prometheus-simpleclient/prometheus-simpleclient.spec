# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           prometheus-simpleclient
Version:        0.16.0
Release:        %autorelease
Summary:        Prometheus client library for Java applications
License:        Apache-2.0
URL:            https://github.com/prometheus/client_java
VCS:            git:https://github.com/prometheus/client_java.git
#!RemoteAsset:  sha256:ec559ab546f5af67670afe747022fe198088ea5a5baafa3071747a9ccb927fe4
Source0:        https://codeload.github.com/prometheus/client_java/tar.gz/refs/tags/parent-%{version}#/client_java-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

%description
The Prometheus Java client collects application metrics and exports them
through an HTTP server or a Pushgateway. The tracer modules add support
for OpenTelemetry exemplars.

%prep
%autosetup -n client_java-parent-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar

# Build the API and exporters used by Flink and HikariCP together with
# their common dependencies. Keep the agent's upstream relocation.
%pom_xpath_remove "pom:modules/pom:module[not(.='simpleclient' or .='simpleclient_tracer' or .='simpleclient_common' or .='simpleclient_httpserver' or .='simpleclient_pushgateway' or .='simpleclient_bom')]"
%pom_remove_plugin :maven-enforcer-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
