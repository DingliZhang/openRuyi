# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-invoker
Version:        2.0.11
Release:        %autorelease
Summary:        API for invoking Maven builds
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-invoker/
VCS:            git:https://github.com/apache/maven-invoker.git
#!RemoteAsset:  sha256:a17904192aa7053c2ec38e5eddcadd78a164b777d3c0f57e1d5414613fc9f23e
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip

BuildArch:      noarch
BuildSystem:    maven
# Preserve the DefaultInvoker Plexus role declared in the release source.
# Downstream for https://github.com/apache/maven-invoker/tree/maven-invoker-2.0.11
Patch2000:      2000-register-default-invoker-with-plexus.patch
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:24)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  unzip

%description
Apache Maven Invoker runs Maven builds from Java with configurable working
directories, repositories, settings, goals, and output handling.

%prep
%autosetup -p1

# Use the same Maven parent as the Plugin Testing reactor.
%pom_set_parent org.apache.maven:maven-parent:24
%pom_xpath_inject pom:project '<groupId>org.apache.maven.shared</groupId>'
%pom_remove_plugin org.codehaus.plexus:plexus-maven-plugin

# Each fixture starts in a fresh directory. The path tests use validate, and
# the build tests invoke package with dependencies from the RPM repository.
sed -i -e '/request.setPomFileName/,/request.setGoals/s/goals.add( "clean" );/goals.add( "validate" );/' \
    -e '/goals.add( "clean" );/d' \
    -e '/InvocationRequest request = new DefaultInvocationRequest();/a\        request.setOffline( true );' \
    src/test/java/org/apache/maven/shared/invoker/DefaultInvokerTest.java
# AntRun 3 uses target for the same property assertions in this fixture.
sed -i 's/<\(\/\?\)tasks>/<\1target>/g' src/test/resources/test-space-properties/pom.xml

%check
unzip -p target/%{name}-%{version}.jar META-INF/plexus/components.xml |
    grep -F '<implementation>org.apache.maven.shared.invoker.DefaultInvoker</implementation>'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
