# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kafka-schema-registry-client
Version:        7.9.1
Release:        %autorelease
Summary:        Java client for the Kafka Schema Registry API
License:        Apache-2.0
URL:            https://github.com/confluentinc/schema-registry
VCS:            git:https://github.com/confluentinc/schema-registry.git
#!RemoteAsset:  sha256:df11f43279b1ea00853f99fccf4af8ccaf34933bf03a0c44ce40fda31bc175e7
Source0:        https://codeload.github.com/confluentinc/schema-registry/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
The Schema Registry client registers and retrieves Avro schemas and
manages subject compatibility settings over the Schema Registry API.

%prep
%autosetup -n schema-registry-%{version}
# The Apache-licensed client is independent of the registry server.
mv client/pom.xml client/src .
%pom_remove_parent
%pom_xpath_inject pom:project "<groupId>io.confluent</groupId><version>%{version}</version>"
# The client declares Mockito twice through the parent test setup.
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_add_dep org.slf4j:slf4j-api

%files -f .mfiles
%doc README.md
%license client/LICENSE

%changelog
%autochangelog
