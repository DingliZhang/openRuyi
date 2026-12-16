# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-jq
Version:        0.0.10
Release:        %autorelease
Summary:        jq query language for Jackson JSON trees
License:        Apache-2.0
URL:            https://github.com/eiiches/jackson-jq
VCS:            git:https://github.com/eiiches/jackson-jq.git
#!RemoteAsset:  sha256:ac103f0700ef17d37f0a81586c0a5ff09facbeadb98f97b0ee97796c17a6a1c0
Source0:        https://codeload.github.com/eiiches/jackson-jq/tar.gz/refs/tags/jackson-jq-parent-%{version}#/jackson-jq-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -pl
BuildOption(build):  jackson-jq
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.jruby.joni:joni)

%description
Jackson jq evaluates jq queries against JSON nodes. The JavaCC parser
and Joni regular expressions support the query language used by Druid.

%prep
%autosetup -n jackson-jq-jackson-jq-parent-%{version}

# Joni now exposes group offsets through the public Region accessors.
find jackson-jq/src/main/java -name '_*ImplFunction.java' -exec sed -i -E \
    -e 's/regions\.numRegs/regions.getNumRegs()/g' \
    -e 's/regions\.beg\[([^]]+)\]/regions.getBeg(\1)/g' \
    -e 's/regions\.end\[([^]]+)\]/regions.getEnd(\1)/g' {} +
# The old JUnit Platform provider only participates in test execution.
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
