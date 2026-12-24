# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           oci-java-sdk
Version:        3.105.0
Release:        %autorelease
Summary:        Oracle Cloud Infrastructure SDK libraries for Java
License:        UPL-1.0 OR Apache-2.0
URL:            https://github.com/oracle/oci-java-sdk
VCS:            git:https://github.com/oracle/oci-java-sdk.git
#!RemoteAsset:  sha256:f2a8dbcc40fad0bd240c588ac0bf426907a639287c094d7456fa5e79b6a6a291
Source0:        https://codeload.github.com/oracle/oci-java-sdk/tar.gz/refs/tags/v%{version}#/oci-java-sdk-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -pl
BuildOption(build):  :oci-java-sdk,:oci-java-sdk-common-httpclient,:oci-java-sdk-circuitbreaker,:oci-java-sdk-common

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(io.github.resilience4j:resilience4j-circuitbreaker)
BuildRequires:  mvn(io.github.resilience4j:resilience4j-core)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Oracle Cloud Infrastructure SDK provides Java clients with
configuration file handling, credentials, HTTP interfaces and a
circuit breaker. MySQL Connector/J uses it for OCI authentication.

%prep
%autosetup -n oci-java-sdk-%{version}

# Resilience4j 2 exposes the configured wait in milliseconds.
sed -i -e '/^[[:space:]]*\.getWaitDurationInOpenState()/s/\.getWaitDurationInOpenState()/\.getWaitIntervalFunctionInOpenState()/' \
    -e 's/\.getSeconds())/.apply(1) \/ 1000)/' \
    bmc-circuitbreaker/src/main/java/com/oracle/bmc/circuitbreaker/internal/resilience4j/OciCircuitBreakerImpl.java
# The SDK root coordinates releases, repository downloads and QA reports.
# Retain dependency management and build the shared modules only.
%pom_xpath_remove pom:build
for dir in bmc-{circuitbreaker,common-httpclient,common}; do
    %pom_remove_plugin :maven-dependency-plugin "$dir"
done
%pom_xpath_set "pom:dependency[pom:artifactId='jakarta.annotation-api']/pom:version" 3 bmc-common

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt THIRD_PARTY_LICENSES.txt

%changelog
%autochangelog
