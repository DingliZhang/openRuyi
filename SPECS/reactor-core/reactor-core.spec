# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reactor-core
Version:        3.9.0
Release:        %autorelease
Summary:        Reactive Streams foundation for Java applications
License:        Apache-2.0
URL:            https://github.com/reactor/reactor-core
VCS:            git:https://github.com/reactor/reactor-core.git
#!RemoteAsset:  sha256:2a61a53fded0fc22f444e4cbc8342372bc91c2031686ecbc82d25004d7ba0068
Source0:        https://codeload.github.com/reactor/reactor-core/tar.gz/refs/tags/v%{version}#/reactor-core-v%{version}.tar.gz
#!RemoteAsset:  sha256:56d7a9d2c2ff70ab3026c63bf5f563062a3dcefa36b0f7a88f303168c55d8ec1
Source1:        https://maven.aliyun.com/repository/central/io/projectreactor/reactor-core/%{version}/reactor-core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  reactor-core/pom.xml
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(io.micrometer:context-propagation)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.projectreactor.tools:blockhound)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.jspecify:jspecify)

%description
Reactor Core implements non-blocking streams with backpressure.
Its Flux and Mono types integrate asynchronous operations with the
Reactive Streams interfaces.

%prep
%autosetup
# Upstream uses StackWalker on modern Java, and a separate scheduler for
# virtual threads on releases that support them.
cp -a reactor-core/src/main/java11/. reactor-core/src/main/java/

cp -p %{SOURCE1} reactor-core/pom.xml
# Preserve the Gradle compileOnly dependencies used by the Java sources.
%pom_add_dep com.google.code.findbugs:jsr305:any:provided reactor-core
%pom_add_dep org.slf4j:slf4j-api:any:provided reactor-core
%pom_add_dep io.micrometer:context-propagation:any:provided reactor-core
%pom_add_dep io.micrometer:micrometer-core:any:provided reactor-core
%pom_add_dep io.projectreactor.tools:blockhound:any:provided reactor-core
%pom_add_plugin :maven-compiler-plugin reactor-core '
    <executions>
        <execution>
            <id>virtual-threads</id>
            <goals><goal>compile</goal></goals>
            <configuration>
                <release>21</release>
                <multiReleaseOutput>true</multiReleaseOutput>
                <compileSourceRoots>
                    <compileSourceRoot>${project.basedir}/src/main/java21</compileSourceRoot>
                </compileSourceRoots>
            </configuration>
        </execution>
    </executions>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin reactor-core '
    <configuration>
        <archive>
            <manifestEntries>
                <Multi-Release>true</Multi-Release>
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
