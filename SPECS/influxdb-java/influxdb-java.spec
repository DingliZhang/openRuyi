# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           influxdb-java
Version:        2.25
Release:        %autorelease
Summary:        Java client for InfluxDB
License:        MIT
URL:            https://github.com/influxdata/influxdb-java
VCS:            git:https://github.com/influxdata/influxdb-java.git
#!RemoteAsset:  sha256:6ead915692abd9d65d03871b4ed6b9fa14729d20b09c49d283a36c206005e73d
Source0:        https://codeload.github.com/influxdata/influxdb-java/tar.gz/refs/tags/influxdb-java-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.squareup.moshi:moshi)
BuildRequires:  mvn(com.squareup.okhttp3:logging-interceptor)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(com.squareup.retrofit2:converter-moshi)
BuildRequires:  mvn(com.squareup.retrofit2:retrofit)
BuildRequires:  mvn(org.msgpack:msgpack-core)

%description
The InfluxDB client implements the HTTP write and query API, including
batch writes, MessagePack responses and annotated object mapping.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Upstream deployment, style and coverage goals are outside the library build.
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :nexus-staging-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
