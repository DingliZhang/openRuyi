# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           exec-maven-plugin
Version:        3.2.0
Release:        %autorelease
Summary:        Maven plugin for running external and Java programs
License:        Apache-2.0
URL:            https://www.mojohaus.org/exec-maven-plugin/
VCS:            git:https://github.com/mojohaus/exec-maven-plugin.git
#!RemoteAsset:  sha256:e823f2e4e4fec934f48103add5ca570d1cf9524d698c87effd33bbdfd6152f37
Source0:        https://maven.aliyun.com/repository/central/org/codehaus/mojo/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:80)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.0.2)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-jdk14)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
The Exec Maven plugin runs either a system command or a Java class as part of
a Maven build.

%prep
%autosetup
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_change_dep :plexus-utils org.codehaus.plexus:plexus-utils:4.0.2

# Packaging checks replace the repository policy and formatting executions.
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions><execution><id>mojo-enforcer-rules</id><phase>none</phase></execution></executions>'
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . \
    '<executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'

# Populate the upstream test class paths from the installed bindings.
mkdir -p target/test-dependencies
for module in slf4j-api slf4j-simple slf4j-jdk14; do
    cp -p "$(xmvn-resolve -c org.slf4j:$module)" target/test-dependencies/$module.jar
done

# Generate Sisu's component index with the installed compiler processor.
%pom_remove_plugin org.eclipse.sisu:sisu-maven-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:proc"
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
<annotationProcessors>
  <annotationProcessor>org.eclipse.sisu.space.SisuIndexAPT6</annotationProcessor>
</annotationProcessors>
<annotationProcessorPaths>
  <path><groupId>org.eclipse.sisu</groupId><artifactId>org.eclipse.sisu.inject</artifactId><version>1.0.0</version></path>
  <path><groupId>javax.inject</groupId><artifactId>javax.inject</artifactId><version>1</version></path>
</annotationProcessorPaths>'

%check
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml > plugin.xml
grep -F '<goal>exec</goal>' plugin.xml
grep -F '<goal>java</goal>' plugin.xml
unzip -p target/%{name}-%{version}.jar META-INF/sisu/javax.inject.Named | grep -Fx 'org.codehaus.mojo.exec.PathsToolchainFactory'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
