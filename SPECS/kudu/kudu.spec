# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kudu
Version:        1.18.3
Release:        %autorelease
Summary:        Java client for Apache Kudu
License:        Apache-2.0
URL:            https://kudu.apache.org/
VCS:            git:https://github.com/apache/kudu.git
#!RemoteAsset:  sha256:ae7b3511d6bf16c911ffe9df63f157e0b68411cd9e16dfc9986de58345ea5c83
Source0:        https://codeload.github.com/apache/kudu/tar.gz/refs/tags/%{version}#/kudu-%{version}.tar.gz
#!RemoteAsset:  sha256:2d5c4795a4c48e8788058a230142de358d465d494fce0e147350ac648b44cdac
Source1:        https://maven.aliyun.com/repository/central/org/apache/kudu/kudu-client/%{version}/kudu-client-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  protobuf-25-compiler
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.protobuf:protobuf-java:3.25.5)
BuildRequires:  mvn(com.sangupta:murmur)
BuildRequires:  mvn(com.stumbleupon:async)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(org.apache.yetus:audience-annotations)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Kudu is a distributed columnar storage engine. This package
provides the Java client and generated protocol classes that applications
use to access Kudu tables.

%prep
%autosetup -n kudu-%{version}

# Kudu generates the client POM from Gradle. The published POM lists
# annotation-only dependencies with a nonstandard "optional" scope.
cp -p %{SOURCE1} pom.xml
%pom_xpath_set "pom:dependency/pom:scope[.='optional']" provided
# Link the libraries that Gradle's Shadow plugin would otherwise embed.
%pom_add_dep com.google.guava:guava:any
%pom_add_dep com.google.protobuf:protobuf-java:3.25.5
%pom_add_dep com.sangupta:murmur:any
%pom_add_dep io.micrometer:micrometer-core:any
%pom_add_dep io.netty:netty-buffer:any
%pom_add_dep io.netty:netty-codec:any
%pom_add_dep io.netty:netty-common:any
%pom_add_dep io.netty:netty-handler:any
%pom_add_dep io.netty:netty-transport:any

# The upstream kudu-proto source set includes every production schema.
src=java/kudu-client/src/main/java
%pom_xpath_inject pom:project "<build><sourceDirectory>$src</sourceDirectory></build>"
include=$(rpm -ql protobuf-25-compiler | sed -n 's|/google/protobuf/descriptor.proto$||p')
find src -name '*.proto' ! -name '*test*' -print0 | sort -z | xargs -0 \
    %{_libexecdir}/protobuf-25/protoc -I src -I "$include" --java_out="$src"

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
