# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global proto_version 1.0.0

Name:           opentelemetry-proto
Version:        1.0.0~alpha
Release:        %autorelease
Summary:        Java bindings for OpenTelemetry protocol messages and services
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-proto-java
VCS:            git:https://github.com/open-telemetry/opentelemetry-proto.git
#!RemoteAsset:  sha256:a13a1a7b76a1f22a0ca2e6c293e176ffef031413ab8ba653a82a1dbc286a3a33
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-proto/tar.gz/refs/tags/v%{proto_version}#/%{name}-v%{proto_version}.tar.gz
#!RemoteAsset:  sha256:4beb92ba86d666f7949e1dd68bb7177d4f9e4be3e13687ae524416f8d888abbe
Source1:        https://maven.aliyun.com/repository/central/io/opentelemetry/proto/opentelemetry-proto/%{proto_version}-alpha/opentelemetry-proto-%{proto_version}-alpha.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  grpc-java-compiler
BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.grpc:grpc-api)
BuildRequires:  mvn(io.grpc:grpc-protobuf)
BuildRequires:  mvn(io.grpc:grpc-stub)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)

%description
Java messages and gRPC collector stubs generated from the OpenTelemetry
protocol for logs, metrics and traces.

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
