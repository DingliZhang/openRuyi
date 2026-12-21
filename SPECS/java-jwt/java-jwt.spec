# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-jwt
Version:        4.6.2
Release:        %autorelease
Summary:        Java implementation of JSON Web Tokens
License:        MIT
URL:            https://github.com/auth0/java-jwt
VCS:            git:https://github.com/auth0/java-jwt.git
#!RemoteAsset:  sha256:a4c5ccabc59076bf66f0098ff3c040511b1551c1412265040e8c36b5ad322fdc
Source0:        https://codeload.github.com/auth0/java-jwt/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
# Upstream generates the Maven metadata from its Gradle build.
#!RemoteAsset:  sha256:d6213dd68dbc7c2f5dcff1aa217f82854292cc5e130237963e1c4d8173d23f4f
Source1:        https://maven.aliyun.com/repository/central/com/auth0/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)

%description
This library creates and verifies JSON Web Tokens and exposes their
claims to Java applications.

%prep
%autosetup
rm -rf gradle/wrapper
mv lib/src .
mv src/main/java/module-info.java .
cp -p %{SOURCE1} pom.xml
# Gradle implementation dependencies are needed on the compiler class path.
%pom_xpath_set "pom:dependency[pom:groupId='com.fasterxml.jackson.core']/pom:scope" compile

%build -a
# Match upstream's compileModuleInfoJava task for the multi-release JAR.
annotations=$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations)
core=$(xmvn-resolve com.fasterxml.jackson.core:jackson-core)
databind=$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind)
javac --release 9 --module-version %{version} --module-path "$annotations:$core:$databind" \
    --patch-module com.auth0.jwt=target/classes \
    -d target/module-info/META-INF/versions/9 module-info.java
printf '%s\n' 'Multi-Release: true' > target/module-info.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/module-info.mf \
    -C target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
