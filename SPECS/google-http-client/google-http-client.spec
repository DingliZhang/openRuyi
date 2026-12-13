# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           google-http-client
Version:        1.47.1
Release:        %autorelease
Summary:        Google HTTP client library for Java
License:        Apache-2.0
URL:            https://googleapis.github.io/google-http-java-client/
VCS:            git:https://github.com/googleapis/google-http-java-client.git
#!RemoteAsset:  sha256:bf19f40c88f976e9e5dd916a3fd6f3879a1d1fe7c0b41ab503f62b09894056c3
Source0:        https://codeload.github.com/googleapis/google-http-java-client/tar.gz/refs/tags/v%{version}#/google-http-java-client-%{version}.tar.gz
#!RemoteAsset:  sha256:a02f5d986b8713dce802179ddfc8c4ddf85486912cdb280a98b2a60742846e26
Source1:        https://maven.aliyun.com/repository/central/com/google/cloud/native-image-shared-config/1.16.0/native-image-shared-config-1.16.0.pom
Patch2000:      2000-use-local-apache-test-server.patch
BuildArch:      noarch
BuildSystem:    maven
# Use the offline profiles without baseline downloads or style checks.
BuildOption(build):  -j -- -P=-clirr-compatibility-check,-animal-sniffer,-checkstyle-tests -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  protobuf-devel
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.grpc:grpc-context)
BuildRequires:  mvn(io.opencensus:opencensus-api)
BuildRequires:  mvn(io.opencensus:opencensus-contrib-http-util)
BuildRequires:  mvn(io.opencensus:opencensus-impl)
BuildRequires:  mvn(io.opencensus:opencensus-testing)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(xmlpull:xmlpull)
BuildRequires:  mvn(xpp3:xpp3_min)

%description
HTTP client library for Java with a pluggable transport and support for
parsing and serializing HTTP content.

%package adapters
Summary:        Additional transports and data formats for Google HTTP Client

%description adapters
Apache HttpClient transport and adapters for Gson, Jackson, protocol
buffers and XML.

%package test
Summary:        Test support for Google HTTP client adapters

%description test
Reusable test cases for Google HTTP client transports and JSON adapters.

%prep
%autosetup -p1 -n google-http-java-client-%{version}
mkdir shared-config
cp -p %{SOURCE1} shared-config/pom.xml
%pom_xpath_inject pom:project/pom:parent '<relativePath>shared-config/pom.xml</relativePath>'
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='google-http-client' or .='google-http-client-bom' or .='google-http-client-test' or .='google-http-client-apache-v2' or .='google-http-client-gson' or .='google-http-client-jackson2' or .='google-http-client-xml' or .='google-http-client-protobuf')]"
%pom_xpath_inject pom:project/pom:modules '<module>shared-config</module>'

# Site reports and formatting checks are not part of packaging.
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-project-info-reports-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_remove_plugin :fmt-maven-plugin
%pom_remove_plugin -r :nexus-staging-maven-plugin

# Keep the direct grpc-context dependency aligned with OpenCensus.
%pom_remove_dep io.grpc:grpc-context
%pom_add_dep_mgmt io.grpc:grpc-bom:any:import . '<type>pom</type>'

# DataMapTest defines its own nested class A.
sed -i '/^import org.checkerframework.checker.units.qual.A;$/d' \
    google-http-client/src/test/java/com/google/api/client/util/DataMapTest.java

# XmlPullParserFactory needs both a parser and a serializer.
%pom_change_dep xpp3:xpp3 xpp3:xpp3_min:any . google-http-client-xml

# Compile the test schema with the distribution's protoc.
%pom_xpath_remove pom:extensions google-http-client-protobuf
%pom_remove_plugin :protobuf-maven-plugin google-http-client-protobuf
pushd google-http-client-protobuf
mkdir -p src/test/java
protoc -I src/test/proto --java_out=src/test/java src/test/proto/simple_proto.proto
popd

%mvn_package ':*:jar:tests:' __noinstall
%mvn_package :google-http-client-test test
%mvn_package :google-http-client-apache-v2 adapters
%mvn_package :google-http-client-gson adapters
%mvn_package :google-http-client-jackson2 adapters
%mvn_package :google-http-client-protobuf adapters
%mvn_package :google-http-client-xml adapters

%files -f .mfiles
%doc README.md
%license LICENSE

%files adapters -f .mfiles-adapters
%license LICENSE

%files test -f .mfiles-test
%license LICENSE

%changelog
%autochangelog
