# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json-path
Version:        2.10.0
Release:        %autorelease
Summary:        Java library for querying and modifying JSON documents
License:        Apache-2.0
URL:            https://github.com/json-path/JsonPath
VCS:            git:https://github.com/json-path/JsonPath.git
#!RemoteAsset:  sha256:b667bfab46178cd5363ce033d6293581b732d7e2346123e62a9a1534b65bd8d4
Source0:        https://codeload.github.com/json-path/JsonPath/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:68caa1e4610b9657ca9a3cb8ee6a6f92be3223197dfa1aa4f2a98c2f4f5f04e5
Source1:        https://maven.aliyun.com/repository/central/com/jayway/jsonpath/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.json.bind:jakarta.json.bind-api)
BuildRequires:  mvn(net.minidev:json-smart)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.jettison:jettison)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
JsonPath selects and updates data in JSON documents using path expressions.
It uses JSON Smart by default and includes adapters for Jackson, Gson,
Jakarta JSON and Jettison.

%prep
%autosetup -n JsonPath-%{name}-%{version}
rm -rf gradle/wrapper
mv json-path/src .
cp -p %{SOURCE1} pom.xml

# The Gradle build publishes implementation dependencies as runtime only.
%pom_change_dep :json-smart net.minidev:json-smart:any:compile
%pom_change_dep :slf4j-api org.slf4j:slf4j-api:any:compile
# Keep the optional providers on the compile class path only.
%pom_add_dep com.fasterxml.jackson.core:jackson-databind::provided
%pom_add_dep com.google.code.gson:gson::provided
%pom_add_dep jakarta.json:jakarta.json-api::provided
%pom_add_dep jakarta.json.bind:jakarta.json.bind-api::provided
%pom_add_dep org.codehaus.jettison:jettison::provided
# The optional JSON.org and Tapestry providers need unavailable libraries.
spi=src/main/java/com/jayway/jsonpath/spi
rm "$spi"/json/{JsonOrg,Tapestry}JsonProvider.java
rm "$spi"/mapper/{JsonOrg,Tapestry}MappingProvider.java

# Match the bundle exports and module name in json-path/build.gradle.
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Automatic-Module-Name>json.path</Automatic-Module-Name>
        <Implementation-Title>%{name}</Implementation-Title>
        <Implementation-Version>%{version}</Implementation-Version>
        <Export-Package>
          com.jayway.jsonpath,com.jayway.jsonpath.spi.cache,
          com.jayway.jsonpath.spi.json,com.jayway.jsonpath.spi.mapper
        </Export-Package>
        <Import-Package>
          com.google.gson.*;resolution:=optional,
          com.fasterxml.jackson.*;resolution:=optional,
          org.codehaus.jettison.*;resolution:=optional,
          jakarta.json.*;resolution:=optional,*
        </Import-Package>
      </instructions>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
