# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kafka-schema-registry-client
Version:        8.4.1
Release:        %autorelease
Summary:        Java client for the Kafka Schema Registry API
License:        Apache-2.0
URL:            https://github.com/confluentinc/schema-registry
VCS:            git:https://github.com/confluentinc/schema-registry.git
#!RemoteAsset:  sha256:a6c5f8972c88501901d2a23e62a16687aa3ab4373596e94a845b0ee056dda34a
Source0:        https://codeload.github.com/confluentinc/schema-registry/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.re2j:re2j)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.httpcomponents.client5:httpclient5)
BuildRequires:  mvn(org.apache.kafka:kafka-clients)
BuildRequires:  mvn(org.bouncycastle:bctls-jdk18on)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.yaml:snakeyaml)

%description
The Schema Registry client registers and retrieves Avro schemas and
manages subject compatibility settings over the Schema Registry API.

%prep
%autosetup -n schema-registry-%{version}
# The client and its schema type libraries are Apache-licensed modules.
# Use the distribution coordinates in place of the server's parent BOM.
for part in schema-types avro-types client; do
    %pom_remove_parent "$part"
    %pom_xpath_inject pom:project "<groupId>io.confluent</groupId><version>%{version}</version>" "$part"
    %pom_remove_plugin :spotless-maven-plugin "$part"
    %pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" "$part"
    %pom_xpath_inject "pom:dependencies/pom:dependency[not(pom:version)]" '<version>any</version>' "$part"
    %pom_add_dep org.slf4j:slf4j-api "$part"
done
%pom_change_dep :kafka-schema-types ::%{version} avro-types
%pom_change_dep :kafka-avro-types ::%{version} client
# The BCSSLSocket interface is provided by the distribution TLS library.
%pom_change_dep :bctls-fips :bctls-jdk18on:any:provided client
%pom_change_dep :swagger-annotations-jakarta :swagger-annotations:any client
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.confluent</groupId>
  <artifactId>schema-registry-client-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>schema-types</module>
    <module>avro-types</module>
    <module>client</module>
  </modules>
</project>
EOF
%mvn_package :schema-registry-client-reactor __noinstall

%files -f .mfiles
%doc README.md
%license client/LICENSE

%changelog
%autochangelog
