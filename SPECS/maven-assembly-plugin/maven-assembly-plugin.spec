# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-assembly-plugin
Version:        3.7.1
Release:        %autorelease
Summary:        Maven plugin for assembling project distributions
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-assembly-plugin/
VCS:            git:https://github.com/apache/maven-assembly-plugin.git
#!RemoteAsset:  sha256:b7d2712f85ae6f50c791a896ca85a73568f77fb4cde15e480c64e9b42c3568e9
Source0:        https://codeload.github.com/apache/maven-assembly-plugin/tar.gz/refs/tags/maven-assembly-plugin-%{version}#/maven-assembly-plugin-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:41)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-filtering)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
The Maven Assembly plugin creates distributable archives from project files,
dependencies, and module outputs using assembly descriptors.

%prep
%autosetup -n maven-assembly-plugin-maven-assembly-plugin-%{version}
cp -p %{SOURCE1} LICENSE

# Generate Maven's injectable component index with the installed Sisu processor.
%pom_remove_plugin org.eclipse.sisu:sisu-maven-plugin
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . '
<configuration>
  <annotationProcessors>
    <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
  </annotationProcessors>
  <annotationProcessorPaths>
    <path><groupId>org.eclipse.sisu</groupId><artifactId>org.eclipse.sisu.inject</artifactId><version>1.0.0</version></path>
    <path><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1</version></path>
  </annotationProcessorPaths>
</configuration>'

%check
jar tf target/%{name}-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents
grep -Fx 'META-INF/sisu/javax.inject.Named' plugin-contents
grep -Fx 'org/apache/maven/plugins/assembly/model/Assembly.class' plugin-contents

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
