# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global sdk_version 2.60.2

Name:           google-common-protos
Version:        2.59.2
Release:        %autorelease
Summary:        Common Google API protocol definitions and Java message classes
License:        Apache-2.0
URL:            https://github.com/googleapis/sdk-platform-java/tree/main/java-common-protos
VCS:            git:https://github.com/googleapis/sdk-platform-java.git
#!RemoteAsset:  sha256:9ddb17f153c6eb605ec76fe39888a5ad9ce29db8b55067bb0ad8a5c8aeb1da60
Source0:        https://codeload.github.com/googleapis/sdk-platform-java/tar.gz/refs/tags/v%{sdk_version}#/sdk-platform-java-v%{sdk_version}.tar.gz
#!RemoteAsset:  sha256:8e4f0a02edeb8ed8ad065602e3dedc520afa6d23c2c3db1c230381cb681d82db
Source1:        https://maven.aliyun.com/repository/central/com/google/api/grpc/proto-google-common-protos/%{version}/proto-google-common-protos-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.protobuf:protobuf-java)

%description
Shared protocol buffer definitions and Java message classes used by
Google APIs, including RPC status and error details.

%prep
%autosetup -n sdk-platform-java-%{sdk_version}
# Use the flattened upstream POM and the Java sources checked in alongside
# their .proto definitions. The separate service bindings require gRPC.
cp -p %{SOURCE1} pom.xml
mv java-common-protos/proto-google-common-protos/src .
mv src/main/proto src/main/resources

%files -f .mfiles
%doc java-common-protos/README.md
%license java-common-protos/proto-google-common-protos/LICENSE

%changelog
%autochangelog
