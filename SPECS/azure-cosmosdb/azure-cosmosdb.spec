# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit bacc1b15cbc13bd036e905b44da9eaa7aaa5ff5e

Name:           azure-cosmosdb
Version:        2.6.16
Release:        %autorelease
Summary:        Asynchronous Azure Cosmos DB client for Java
License:        MIT
URL:            https://github.com/Azure/azure-cosmosdb-java
VCS:            git:https://github.com/Azure/azure-cosmosdb-java.git
#!RemoteAsset:  sha256:c2d270445c7748e75d028313371516b8c309e955e9c88adc737f571f63d8d30a
Source0:        https://codeload.github.com/Azure/azure-cosmosdb-java/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :azure-cosmosdb
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.datatype:jackson-datatype-jsr310)
BuildRequires:  mvn(com.fasterxml.uuid:java-uuid-generator)
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(com.github.davidmoten:rxjava-extras)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-validator:commons-validator)
BuildRequires:  mvn(io.netty:netty-codec-http)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-handler-proxy)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.reactivex:rxjava)
BuildRequires:  mvn(io.reactivex:rxjava-string)
BuildRequires:  mvn(io.reactivex:rxnetty)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
This SDK includes gateway and direct connections for the Azure Cosmos DB
SQL API. The YARN Timeline Service document store uses its RxJava client.

%prep
%autosetup -n azure-cosmosdb-java-%{commit}
# Build the complete client and its transports without the sample applications.
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
# Guava no longer supplies javax.annotation.Nonnull transitively.
%pom_add_dep com.google.code.findbugs:jsr305:any:provided direct-impl
# Micrometer now uses JSpecify for nullable meter configuration keys.
%pom_add_dep org.jspecify:jspecify:any:provided direct-impl
sed -i 's/io.micrometer.core.lang.Nullable/org.jspecify.annotations.Nullable/' \
    direct-impl/src/main/java/com/microsoft/azure/cosmosdb/internal/directconnectivity/rntbd/RntbdMetrics.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
