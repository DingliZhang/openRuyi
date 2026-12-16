# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           classmate
Version:        1.7.3
Release:        %autorelease
Summary:        Java type introspection with generic parameter resolution
License:        Apache-2.0
URL:            https://github.com/FasterXML/java-classmate
VCS:            git:https://github.com/FasterXML/java-classmate.git
#!RemoteAsset:  sha256:29977c31b2dfeb79f79b5c212ecbae313ce7081fb01ec03a4eaacee347c8ef35
Source0:        https://codeload.github.com/FasterXML/java-classmate/tar.gz/refs/tags/classmate-%{version}#/java-classmate-classmate-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
ClassMate resolves Java type parameters and provides access to inherited
fields, methods and annotations with their generic types.

%prep
%autosetup -n java-classmate-classmate-%{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :moditect-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin

%build -a
javac --release 9 --module-version %{version} \
    --patch-module com.fasterxml.classmate=target/classes \
    -d target/module-info/META-INF/versions/9 src/moditect/module-info.java
echo 'Multi-Release: true' > target/module-info.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/module-info.mf \
    -C target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
