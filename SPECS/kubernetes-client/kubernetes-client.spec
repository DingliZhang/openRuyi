# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kubernetes-client
Version:        8.0.0
Release:        %autorelease
Summary:        Fabric8 Java client for Kubernetes
License:        Apache-2.0
URL:            https://github.com/fabric8io/kubernetes-client
VCS:            git:https://github.com/fabric8io/kubernetes-client.git
#!RemoteAsset:  sha256:02085d826a0b823e075e3d9aadee7b5024ca827e81ca34374123df65459e7120
Source0:        https://codeload.github.com/fabric8io/kubernetes-client/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :kubernetes-client,:kubernetes-httpclient-okhttp,:kubernetes-httpclient-jdk,:kubernetes-model-kustomize,:volcano-client

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.squareup.okhttp3:logging-interceptor)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp-bom:pom:)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp-jvm)
BuildRequires:  mvn(com.squareup.okio:okio)
BuildRequires:  mvn(io.smallrye:jandex-maven-plugin)
BuildRequires:  mvn(io.sundr:builder-annotations)
BuildRequires:  mvn(io.sundr:sundr-codegen-velocity-nodeps)
BuildRequires:  mvn(io.sundr:transform-annotations)
BuildRequires:  mvn(io.vertx:vertx-core)
BuildRequires:  mvn(io.vertx:vertx-web-client)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.awaitility:awaitility)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.osgi:org.osgi.service.component.annotations)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine)
BuildRequires:  mvn(tools.jackson.core:jackson-core)
BuildRequires:  mvn(tools.jackson.core:jackson-databind)
BuildRequires:  mvn(tools.jackson.dataformat:jackson-dataformat-yaml)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)

%description
Fabric8 provides a Java API for Kubernetes resources, a generated object
model, the Volcano scheduling extension, and HTTP clients using the JDK, OkHttp and Vert.x transports.

%prep
%autosetup
# Use the committed model builders and run annotation processing for the client.
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '<proc>full</proc>'
%pom_remove_plugin :buildnumber-maven-plugin kubernetes-model-generator
# Maven reads the Jackson 2 BOMs of the generator and validator and
# loads the Gradle plugin before narrowing the reactor.
%pom_remove_plugin :gradle-api-maven-plugin java-generator

# The version string is the only templated source.
%pom_remove_plugin :templating-maven-plugin kubernetes-client{,-api}
version=io/fabric8/kubernetes/client/Version.java
sed 's/${project.version}/%{version}/g' kubernetes-client-api/src/main/java-templates/"$version" \
    > kubernetes-client-api/src/main/java/"$version"

# These plugins run code coverage, test programs and source-format checks.
%pom_remove_plugin :jacoco-maven-plugin . httpclient-{jdk,okhttp,vertx-5}
%pom_remove_plugin :exec-maven-plugin httpclient-{jdk,okhttp,vertx-5}
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :license-maven-plugin

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
