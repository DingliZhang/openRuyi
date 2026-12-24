# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-codegen
Version:        5.2.5
Release:        %autorelease
Summary:        Java API code generator for Vert.x
License:        Apache-2.0
URL:            https://github.com/eclipse-vertx/vertx-codegen
VCS:            git:https://github.com/eclipse-vertx/vertx-codegen.git
#!RemoteAsset:  sha256:506d6ea8c6ae2c2719c85fea21b47f539264e2587a207676a09f6d6d9d8ab95b
Source0:        https://codeload.github.com/eclipse-vertx/vertx-codegen/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(io.vertx:vertx-dependencies:pom:)
BuildRequires:  mvn(io.vertx:vertx-docgen-processor::processor:)
BuildRequires:  mvn(io.vertx:vertx5-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)

%description
Vert.x Codegen uses annotation processing to create language bindings,
data object converters and metadata for Vert.x APIs.

%prep
%autosetup
# os-maven-plugin and the extra source archives are for test generators.
%pom_xpath_remove pom:build/pom:extensions vertx-codegen-{processor,protobuf}
%pom_remove_plugin :moditect-maven-plugin vertx-codegen-{processor,json}
# Preserve the upstream JPMS names used by Vert.x Core without Moditect.
for module in processor json; do
    %pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions/pom:execution[pom:id='default-jar']/pom:configuration" \
        "<archive><manifestEntries><Automatic-Module-Name>io.vertx.codegen.$module</Automatic-Module-Name></manifestEntries></archive>" "vertx-codegen-$module"
done
%pom_remove_plugin :maven-dependency-plugin vertx-codegen-{processor,protobuf}
%pom_remove_plugin :maven-processor-plugin vertx-codegen-processor
%pom_remove_plugin :protobuf-maven-plugin vertx-codegen-protobuf
%pom_remove_plugin :build-helper-maven-plugin vertx-codegen-processor
%pom_xpath_remove "pom:descriptor[not(contains(.,'/processor.xml'))]" vertx-codegen-processor
%mvn_package :vertx-codegen-processor:jar:processor: __default
%mvn_package :vertx-codegen:jar:processor: __default
# The default classifier path collides with the vertx-codegen-processor artifact.
%mvn_file :vertx-codegen:jar:processor: %{name}/vertx-codegen-apt

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
