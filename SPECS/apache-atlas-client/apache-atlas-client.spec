# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           apache-atlas-client
Version:        2.4.0
Release:        %autorelease
Summary:        Apache Atlas metadata model and Java REST client
License:        Apache-2.0
URL:            https://atlas.apache.org/
VCS:            git:https://github.com/apache/atlas.git
#!RemoteAsset:  sha256:8e47523d3c0d7003f3304a2ab7040b218172339c60b9b94d6a9acfafa17c47c9
Source0:        https://codeload.github.com/apache/atlas/tar.gz/refs/tags/release-%{version}#/apache-atlas-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.sun.jersey.contribs:jersey-multipart)
BuildRequires:  mvn(com.sun.jersey:jersey-client)
BuildRequires:  mvn(com.sun.jersey:jersey-core)
BuildRequires:  mvn(com.sun.jersey:jersey-json)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-configuration:commons-configuration)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(commons-validator:commons-validator)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.ws.rs:jsr311-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.springframework:spring-context)

%description
The Apache Atlas Java client reads and updates metadata through the Atlas
REST API. It includes the shared metadata types, authenticated client
transport and version 2 client for entity, type and replication requests.
Applications supply a Hadoop runtime for the client.

%prep
%autosetup -n atlas-release-%{version}

# Limit the parent reactor to the shared model and V2 client. Omit the
# server's BOM imports, graph backends, distribution and test executions.
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='intg' and .!='client']"
%pom_disable_module client-v1 client
%pom_xpath_remove pom:project/pom:profiles
%pom_xpath_remove pom:project/pom:repositories
%pom_xpath_remove pom:project/pom:build/pom:pluginManagement
%pom_xpath_remove pom:project/pom:build/pom:plugins
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import']"
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:artifactId!='slf4j-api']"
%pom_xpath_remove pom:project/pom:build intg
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" intg client

# The three modules need Hadoop authentication and configuration APIs.
# The client API isolates the Jersey 2 providers used by Hadoop services.
%pom_remove_dep :hadoop-common intg
%pom_add_dep org.apache.hadoop:hadoop-client-api:any:provided
%pom_remove_dep :commons-configuration2 intg
%pom_remove_dep :jackson-jaxrs-base intg
%pom_remove_dep :jackson-jaxrs-json-provider intg
%pom_add_dep com.fasterxml.jackson.core:jackson-core:any intg
%pom_add_dep com.fasterxml.jackson.core:jackson-databind:any intg
%pom_add_dep com.sun.jersey:jersey-core:any intg
%pom_add_dep commons-codec:commons-codec:any intg
%pom_add_dep commons-lang:commons-lang:any intg
%pom_add_dep javax.ws.rs:jsr311-api:any intg
%pom_add_dep javax.xml.bind:jaxb-api:any intg
%pom_add_dep org.apache.commons:commons-compress:any intg

# Use the same Guava annotation in the model and both client modules.
sed -i 's/org.apache.curator.shaded.com.google.common/com.google.common/' \
    intg/src/main/java/org/apache/atlas/type/AtlasEntityType.java
%pom_add_dep com.google.guava:guava:any intg

# AtlasBaseClient uses Jersey URLConnection and Jackson POJO mapping.
%pom_remove_dep :httpclient client/common
%pom_add_dep com.fasterxml.jackson.jaxrs:jackson-jaxrs-json-provider:any client/common
%pom_add_dep com.sun.jersey:jersey-json:any client/common
%pom_add_dep commons-io:commons-io:any client/common

# Include the same legal resources at every module depth. Keep the
# release tag and source timestamp in the build information resource.
%pom_xpath_set 'pom:resource[pom:targetPath="META-INF"]/pom:directory' '${maven.multiModuleProjectDirectory}'
epoch=${SOURCE_DATE_EPOCH:-$(stat -c %%Y LICENSE)}
sed -i -e 's/^build.user=.*/build.user=openRuyi/' \
    -e "s/^build.epoch=.*/build.epoch=$epoch/" \
    -e 's/^vc.revision=.*/vc.revision=release-%{version}/' \
    -e 's|^vc.source.url=.*|vc.source.url=https://github.com/apache/atlas|' \
    intg/src/main/resources/atlas-buildinfo.properties

chmod a-x LICENSE NOTICE README.txt

%files -f .mfiles
%doc README.txt
%license LICENSE NOTICE

%changelog
%autochangelog
