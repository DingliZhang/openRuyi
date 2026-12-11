# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-dependency-tree
Version:        3.2.1
Release:        %autorelease
Summary:        Apache Maven dependency tree and graph APIs
License:        Apache-2.0
URL:            https://maven.apache.org/shared/maven-dependency-tree/
VCS:            git:https://github.com/apache/maven-dependency-tree.git
#!RemoteAsset:  sha256:91adaf6bc2e04575288c35681cad3bc9766fa24f5194cc10990991bcd703b24b
Source0:        https://repo.maven.apache.org/maven2/org/apache/maven/shared/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-components:pom:37)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  unzip

%description
The Apache Maven Dependency Tree library builds graphs and trees for
resolving and inspecting Maven project dependencies.

%prep
%autosetup -p1

# Maven Resolver is the maintained implementation of the org.eclipse.aether API.
%pom_change_dep org.eclipse.aether:aether-api org.apache.maven.resolver:maven-resolver-api:1.9.22:provided
%pom_change_dep org.eclipse.aether:aether-util org.apache.maven.resolver:maven-resolver-util:1.9.22:provided

# Generate the Sisu index with the compiler processor from the Sisu runtime.
%pom_remove_plugin org.eclipse.sisu:sisu-maven-plugin
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . \
    '<configuration><annotationProcessors><annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor></annotationProcessors><annotationProcessorPaths><path><groupId>org.eclipse.sisu</groupId><artifactId>org.eclipse.sisu.inject</artifactId><version>1.0.0</version></path><path><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1</version></path></annotationProcessorPaths></configuration>'

# The ASF parent temporarily omits the remote resources plugin in the candidate.
%pom_remove_plugin org.apache.rat:apache-rat-plugin
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
jar tf target/%{name}-%{version}.jar > target/jar-contents
grep -Fx 'org/apache/maven/shared/dependency/graph/DependencyGraphBuilder.class' target/jar-contents
grep -Fx 'META-INF/sisu/javax.inject.Named' target/jar-contents
grep -Fx 'META-INF/LICENSE' target/jar-contents
grep -Fx 'META-INF/NOTICE' target/jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
