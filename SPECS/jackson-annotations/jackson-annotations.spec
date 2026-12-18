# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-annotations
Version:        2.21
Release:        %autorelease
Summary:        Core Jackson data-binding annotations
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-annotations
VCS:            git:https://github.com/FasterXML/jackson-annotations.git
#!RemoteAsset:  sha256:5b5147291a169c0118ed70233ff73e6c124121f0b5b3b1022073da0606ffbd57
Source0:        https://codeload.github.com/FasterXML/jackson-annotations/tar.gz/refs/tags/jackson-annotations-%{version}#/jackson-annotations-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
Jackson annotations control property names, visibility, type information,
and serialization for the Jackson family of JSON libraries.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The RPM build does not publish to Maven Central or generate release metadata.
%pom_remove_plugin org.cyclonedx:cyclonedx-maven-plugin
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin org.gradlex:gradle-module-metadata-maven-plugin
# Compile the upstream module descriptor with javac below.
%pom_remove_plugin org.moditect:moditect-maven-plugin

%build -a
# Compile the same descriptor used by the upstream Moditect plugin.
javac --release 9 --module-version %{version} --patch-module com.fasterxml.jackson.annotation=target/classes \
    -d target/module-info src/moditect/module-info.java
jar --update --file target/%{name}-%{version}.jar \
    -C target/module-info module-info.class

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
