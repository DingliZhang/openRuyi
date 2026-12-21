# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-unixsocket
Version:        0.39.10
Release:        %autorelease
Summary:        Unix domain sockets for Java NIO
License:        Apache-2.0
URL:            https://github.com/jnr/jnr-unixsocket
VCS:            git:https://github.com/jnr/jnr-unixsocket.git
#!RemoteAsset:  sha256:37f8c63ef880f3a9f26d5d18ed5348fb6945e7dd0a79e019cf5fcaea1262454f
Source0:        https://codeload.github.com/jnr/jnr-unixsocket/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.jnr:jnr-constants)
BuildRequires:  mvn(com.github.jnr:jnr-enxio)
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(com.github.jnr:jnr-posix)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR Unixsocket supports Unix domain stream and datagram sockets in Java.
It uses JNR FFI and Enxio to expose native sockets through channel APIs.

%prep
%autosetup -n %{name}-%{name}-%{version}
# WebDAV is only used for publishing releases.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_dep junit:junit
# Use the regular JAR with system dependencies. Omit the test and bundled JARs.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions"
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-pmd-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
