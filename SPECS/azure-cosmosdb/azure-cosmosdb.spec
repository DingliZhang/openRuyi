# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           azure-cosmosdb
Version:        2.4.5
Release:        %autorelease
Summary:        Asynchronous Azure Cosmos DB client for Java
License:        MIT
URL:            https://github.com/Azure/azure-cosmosdb-java
VCS:            git:https://github.com/Azure/azure-cosmosdb-java.git
#!RemoteAsset:  sha256:a6d2c7dda221ec66d682b8a846c9a93424e75c8b8338b163740852679b67a71b
Source0:        https://codeload.github.com/Azure/azure-cosmosdb-java/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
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
BuildRequires:  mvn(com.fasterxml.uuid:java-uuid-generator)
BuildRequires:  mvn(com.github.davidmoten:rxjava-extras)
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
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
This SDK includes gateway and direct connections for the Azure Cosmos DB
SQL API. The YARN Timeline Service document store uses its RxJava client.

%prep
%autosetup -n azure-cosmosdb-java-%{version}
# Build the complete client and its transports without the sample applications.
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
