# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global proto_version 1.5.0

Name:           opentelemetry-proto
Version:        1.5.0~alpha
Release:        %autorelease
Summary:        Java bindings for OpenTelemetry protocol messages and services
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-proto-java
VCS:            git:https://github.com/open-telemetry/opentelemetry-proto.git
#!RemoteAsset:  sha256:08f40636adbc5f33d2084bd8e7b64e491dd0239d1a95021dbffbdf1ca8cea454
Source0:        https://codeload.github.com/open-telemetry/opentelemetry-proto/tar.gz/refs/tags/v%{proto_version}#/%{name}-v%{proto_version}.tar.gz
#!RemoteAsset:  sha256:44f33356298f881a0db4f895000adf683fd8e4da52d9bd712c90c50f803431b9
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
