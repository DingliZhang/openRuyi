# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reactor-core
Version:        3.4.41
Release:        %autorelease
Summary:        Reactive Streams foundation for Java applications
License:        Apache-2.0
URL:            https://github.com/reactor/reactor-core
VCS:            git:https://github.com/reactor/reactor-core.git
#!RemoteAsset:  sha256:cf478797f96e6a18530ce69ee491602bda44b4ba3c96726af302cb212fb0dbef
Source0:        https://codeload.github.com/reactor/reactor-core/tar.gz/refs/tags/v%{version}#/reactor-core-v%{version}.tar.gz
#!RemoteAsset:  sha256:69196b95c9eb447404c3e0806f795fd3a5390f10b594e44f8de320da57def114
Source1:        https://maven.aliyun.com/repository/central/io/projectreactor/reactor-core/%{version}/reactor-core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Use StackWalker for Reactor traces on modern JDKs.
Patch0:         2000-use-stackwalker-on-modern-jdks.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  reactor-core/pom.xml
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Reactor Core implements non-blocking streams with backpressure.
Its Flux and Mono types integrate asynchronous operations with the
Reactive Streams interfaces.

%prep
%autosetup -p1
cp -p %{SOURCE1} reactor-core/pom.xml
# Preserve the Gradle compileOnly dependencies used by the Java sources.
%pom_add_dep com.google.code.findbugs:jsr305:any:provided reactor-core
%pom_add_dep io.micrometer:micrometer-core:any:provided reactor-core
%pom_add_dep io.projectreactor.tools:blockhound:any:provided reactor-core
%pom_add_dep org.slf4j:slf4j-api:any:provided reactor-core
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin reactor-core '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>reactor.core</Automatic-Module-Name>
                <Implementation-Title>reactor-core</Implementation-Title>
                <Implementation-Version>%{version}</Implementation-Version>
            </manifestEntries>
        </archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
