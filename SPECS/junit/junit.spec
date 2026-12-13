# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit
Version:        4.13.2
Release:        %autorelease
Summary:        Unit testing framework for Java
License:        EPL-1.0
URL:            https://github.com/junit-team/junit4
VCS:            git:https://github.com/junit-team/junit4.git
#!RemoteAsset:  sha256:1b6d700fc374c82951d247f6d80238951d87c61661ceb151f9fbf40f65413561
Source0:        %{url}/archive/refs/tags/r%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildArch:      noarch
BuildSystem:    maven

# Upstream compatibility with JDKs that disable the SecurityManager.
# https://github.com/junit-team/junit4/commit/6ba9c4dc1e71e9ceb2e35991e8fc0e4aee69ad6e
Patch0:         1000-Remove-SecurityManager-from-command-line-tests.patch

# Debian compatibility fix for Hamcrest.
# https://sources.debian.org/patches/junit4/4.13.2-6/
Patch1:         2000-hamcrest-compatibility.patch

# Debian compatibility fix for the ThreadGroup API.
# https://sources.debian.org/patches/junit4/4.13.2-6/
Patch2:         2001-java21-compatibility.patch

# Hamcrest 2.1 removed its build-time Factory annotation.
# https://github.com/hamcrest/JavaHamcrest/blob/v3.0/CHANGES.md
Patch3:         2002-remove-obsolete-hamcrest-factory-annotations.patch

BuildOption(build):  -j
BuildOption(build):  -- -DjdkVersion=1.8 -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit47)

%description
JUnit 4 is a framework for writing and running unit tests in Java.
It provides assertions, test annotations, test runners, and support
for suites and parameterized tests.

%prep
%autosetup -n junit4-r%{version} -p1
# Resolve Hamcrest from the system repository for both compilation and tests.
find . -name '*.jar' -delete
sed 's/@version@/%{version}/g' src/main/java/junit/runner/Version.java.template \
    > src/main/java/junit/runner/Version.java
# Hamcrest now ships the core and library matchers together.
%pom_change_dep org.hamcrest:hamcrest-core org.hamcrest:hamcrest:any
%pom_remove_dep org.hamcrest:hamcrest-library
%mvn_file junit:junit junit-%{version} junit

# Use the RPM compiler and test runner, and generate Version.java during prep.
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin com.google.code.maven-replacer-plugin:replacer
%pom_remove_plugin org.codehaus.mojo:animal-sniffer-maven-plugin

%files -f .mfiles
%doc README.md
%license LICENSE-junit.txt NOTICE.txt

%changelog
%autochangelog
