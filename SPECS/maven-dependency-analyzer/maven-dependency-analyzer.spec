# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-dependency-analyzer
Version:        1.13.2
Release:        %autorelease
Summary:        Analysis of Maven project dependencies
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-dependency-analyzer/
VCS:            git:https://github.com/apache/maven-dependency-analyzer.git
#!RemoteAsset:  sha256:27c67ec8f81bd3bdb860f4a15d9cf785de01fef655d22f9b55d379a70408ed3d
Source0:        https://archive.apache.org/dist/maven/shared/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:39)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  unzip

%description
The Maven Dependency Analyzer inspects project bytecode to identify used
and unused dependencies and dependencies missing from declarations.

%prep
%autosetup -p1

# Generate the Sisu index using its compiler processor.
%pom_remove_plugin org.eclipse.sisu:sisu-maven-plugin
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . \
    '<configuration><annotationProcessors><annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor></annotationProcessors><annotationProcessorPaths><path><groupId>org.eclipse.sisu</groupId><artifactId>org.eclipse.sisu.inject</artifactId><version>1.0.0</version></path><path><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1</version></path></annotationProcessorPaths></configuration>'
%pom_remove_plugin org.apache.rat:apache-rat-plugin
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
jar tf target/%{name}-%{version}.jar > target/jar-contents
grep -Fx 'org/apache/maven/shared/dependency/analyzer/ProjectDependencyAnalyzer.class' target/jar-contents
grep -Fx 'META-INF/sisu/javax.inject.Named' target/jar-contents
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
