# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global codegen_commit 5df4512d1615444abc39bdc10b8701caaca9d31d

Name:           rabbitmq-java-client
Version:        5.39.0
Release:        %autorelease
Summary:        AMQP 0-9-1 client for RabbitMQ
License:        Apache-2.0
URL:            https://github.com/rabbitmq/rabbitmq-java-client
VCS:            git:https://github.com/rabbitmq/rabbitmq-java-client.git
#!RemoteAsset:  sha256:176e792d7446902f22aacc99e65be8224671227cfe5110f44cb1a7b69929c9b4
Source0:        https://codeload.github.com/rabbitmq/rabbitmq-java-client/tar.gz/refs/tags/v%{version}#/rabbitmq-java-client-%{version}.tar.gz
#!RemoteAsset:  sha256:9362cff9d957d9c7acf0b2933962ba9d094b2fda8fe66d0471da31f51905ef34
Source1:        https://codeload.github.com/rabbitmq/rabbitmq-codegen/tar.gz/%{codegen_commit}#/rabbitmq-codegen-%{codegen_commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  python3
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.micrometer:micrometer-observation)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.5)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The RabbitMQ Java client implements AMQP 0-9-1 with Netty transport,
automatic connection recovery, metrics and tracing support.

%prep
%autosetup -a 1
# Call the upstream generator directly instead of the Groovy launcher.
export PYTHONPATH=$PWD/rabbitmq-codegen-%{codegen_commit}
protocol=$PYTHONPATH/amqp-rabbitmq-0.9.1.json
python3 codegen.py header "$protocol" src/main/java/com/rabbitmq/client/AMQP.java
python3 codegen.py body "$protocol" src/main/java/com/rabbitmq/client/impl/AMQImpl.java
%pom_remove_plugin :groovy-maven-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-APACHE2 LICENSE-GPL2 LICENSE-MPL-RabbitMQ

%changelog
%autochangelog
