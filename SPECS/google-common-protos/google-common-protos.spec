# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global suite_version 1.100.1

Name:           google-common-protos
Version:        2.85.0
Release:        %autorelease
Summary:        Common Google API protocol definitions and Java message classes
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-java/tree/main/java-common-protos
VCS:            git:https://github.com/googleapis/google-cloud-java.git
#!RemoteAsset:  sha256:5df169f496f8eabad5bcd18f35a375983dde79f4b160edfc56a018a9d603d83f
Source0:        https://codeload.github.com/googleapis/google-cloud-java/tar.gz/refs/tags/v%{suite_version}#/google-cloud-java-v%{suite_version}.tar.gz
#!RemoteAsset:  sha256:8c8aa90c00f596e8ad15b4c75bd28b2d4c21db794571703e8c2f5af0259399dc
Source1:        https://maven.aliyun.com/repository/central/com/google/api/grpc/proto-google-common-protos/%{version}/proto-google-common-protos-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.protobuf:protobuf-java)

%description
Shared protocol buffer definitions and Java message classes used by
Google APIs, including RPC status and error details.

%prep
%autosetup -c -T
archive=google-cloud-java-%{suite_version}
tar -xf %{SOURCE0} --strip-components=1 "$archive"/{LICENSE,java-common-protos}
# Use the flattened upstream POM and the Java sources checked in alongside
# their .proto definitions. The separate service bindings require gRPC.
cp -p %{SOURCE1} pom.xml
mv java-common-protos/proto-google-common-protos/src .
mv src/main/proto src/main/resources

%files -f .mfiles
%doc java-common-protos/README.md
%license LICENSE

%changelog
%autochangelog
