# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mojo-executor
Version:        2.4.1
Release:        %autorelease
Summary:        Invoke a Maven plugin from another plugin
License:        Apache-2.0
URL:            https://mojo-executor.github.io/mojo-executor/
VCS:            git:https://github.com/mojo-executor/mojo-executor.git
#!RemoteAsset:  sha256:6e5c28fa6e1ba027966bac68e5fb4c6cc04d4384d97c9e0585110d87f94bb6bb
Source0:        https://codeload.github.com/mojo-executor/mojo-executor/tar.gz/refs/tags/mojo-executor-parent-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-embedder)
BuildRequires:  mvn(org.apache.maven:maven-model)
# The imported Maven 3.9.11 model inherits from maven-parent 45.
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:45)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  unzip

%description
Mojo Executor gives Maven plugin authors a Java API to invoke a goal
of another plugin in the current Maven session. It also provides the
execute-mojo goal for use in Maven projects.

%prep
%autosetup -n mojo-executor-mojo-executor-parent-%{version}
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin

# Invoker launches separate projects after package and requires an online
# repository for their pinned plugin versions. Keep the reactor unit tests.
%pom_remove_plugin :maven-invoker-plugin mojo-executor-maven-plugin

%check
unzip -p mojo-executor-maven-plugin/target/mojo-executor-maven-plugin-%{version}.jar \
    META-INF/maven/plugin.xml > plugin.xml
grep -F '<goal>execute-mojo</goal>' plugin.xml

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
