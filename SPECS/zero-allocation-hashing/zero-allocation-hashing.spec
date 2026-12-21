# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           zero-allocation-hashing
Version:        2026.1
Release:        %autorelease
Summary:        Hash functions for Java primitives, strings, arrays and buffers
License:        Apache-2.0
URL:            https://github.com/OpenHFT/Zero-Allocation-Hashing
VCS:            git:https://github.com/OpenHFT/Zero-Allocation-Hashing.git
#!RemoteAsset:  sha256:d38c24ce29f81e438f5bb6df1643a2b89b37df4adffc85446fcefbc588789da3
Source0:        https://codeload.github.com/OpenHFT/Zero-Allocation-Hashing/tar.gz/refs/tags/%{name}-%{version}#/Zero-Allocation-Hashing-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Access direct buffers without exporting sun.nio.ch.
Patch0:         2000-direct-buffers.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dproject.target.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.jetbrains:annotations)

%description
OpenHFT Zero Allocation Hashing provides non-cryptographic hash functions
that read Java objects and buffers directly, without allocating a temporary
byte array for each input.

%prep
%autosetup -p1 -n Zero-Allocation-Hashing-%{name}-%{version}
%pom_remove_parent
%pom_xpath_inject pom:project "<groupId>net.openhft</groupId>"
%pom_change_dep com.intellij:annotations org.jetbrains:annotations
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.adoc
%license LICENSE

%changelog
%autochangelog
