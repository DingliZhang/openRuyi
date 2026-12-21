# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global proto_version 1.12.0

Name:           opentelemetry-proto
Version:        1.12.0~alpha
Release:        %autorelease
Summary:        Java bindings for OpenTelemetry protocol messages and services
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-proto-java
VCS:            git:https://github.com/open-telemetry/opentelemetry-proto.git
#!RemoteAsset:  sha256:18435f60c0e9b4224161c392a52255609c46f533e7fe3a0dafc3214e48f13aaf
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-proto/tar.gz/refs/tags/v%{proto_version}#/%{name}-v%{proto_version}.tar.gz
#!RemoteAsset:  sha256:a5aad301d2f3041fb7e8b5187d703f447e5f8fd02f1b9e2be4e1b724a3fec949
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/proto/opentelemetry-proto/%{proto_version}-alpha/opentelemetry-proto-%{proto_version}-alpha.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  grpc-java-compiler
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)

%description
Java messages and gRPC collector stubs generated from the OpenTelemetry
protocol for logs, metrics, profiles and traces.

%prep
%autosetup -n %{name}-%{proto_version}
cp -p %{SOURCE1} pom.xml
# The Java Gradle build uses these compile-only dependencies for the stubs.
%pom_add_dep javax.annotation:javax.annotation-api:any:provided
%pom_add_dep io.grpc:grpc-api:any:provided
%pom_add_dep io.grpc:grpc-protobuf:any:provided
%pom_add_dep io.grpc:grpc-stub:any:provided

%build -p
mkdir -p src/main/{java,resources}
find opentelemetry -name '*.proto' -exec cp --parents -p -t src/main/resources/ {} +
protoc -I . --java_out=src/main/java --grpc-java_out=@generated=javax:src/main/java \
    $(find opentelemetry -name '*.proto' | sort)

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
