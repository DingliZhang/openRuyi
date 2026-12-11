# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-build-helper-plugin
Version:        3.4.0
Release:        %autorelease
Summary:        Maven plugin for additional build inputs and properties
License:        MIT
URL:            https://www.mojohaus.org/build-helper-maven-plugin/
VCS:            git:https://github.com/mojohaus/build-helper-maven-plugin.git
#!RemoteAsset:  sha256:e2dc8a26861558ea1ad6c80d592e88b19caf5cdde8c234e121a45ed1e9d633a7
Source0:        https://maven.aliyun.com/repository/central/org/codehaus/mojo/build-helper-maven-plugin/%{version}/build-helper-maven-plugin-%{version}-source-release.zip
# Keep the generated help goal published with the release.
#!RemoteAsset:  sha256:e181875467fcb0d712e6a3cbb624c1e813c091e370812b133a1a9274ad658e4c
Source1:        https://maven.aliyun.com/repository/central/org/codehaus/mojo/build-helper-maven-plugin/%{version}/build-helper-maven-plugin-%{version}-sources.jar
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache-extras.beanshell:bsh)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:file-management)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:80)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
The Build Helper Maven plugin adds source and resource roots, attaches
artifacts, and computes properties used during the Maven build.

%prep
%autosetup -n build-helper-maven-plugin-%{version}
%pom_xpath_set pom:parent/pom:version 80

unzip -q %{SOURCE1} "org/codehaus/mojo/build_helper_maven_plugin/HelpMojo.java" -d src/main/java
# Override inherited build-only goals for the offline RPM build.
sed -i '/^  <profiles>$/i  <build><plugins>\n    <plugin><artifactId>maven-plugin-plugin</artifactId><executions><execution><id>help-mojo</id><phase>none</phase></execution></executions></plugin>\n    <plugin><artifactId>maven-enforcer-plugin</artifactId><executions><execution><id>mojo-enforcer-rules</id><phase>none</phase></execution></executions></plugin>\n    <plugin><groupId>com.diffplug.spotless</groupId><artifactId>spotless-maven-plugin</artifactId><executions><execution><id>spotless-check</id><phase>none</phase></execution></executions></plugin>\n  </plugins></build>' pom.xml

%check
unzip -p target/build-helper-maven-plugin-%{version}.jar META-INF/maven/plugin.xml > plugin.xml
for goal in add-source add-test-source add-resource add-test-resource attach-artifact bsh-property regex-property help; do
    grep -F "<goal>$goal</goal>" plugin.xml
done
unzip -t target/build-helper-maven-plugin-%{version}.jar META-INF/maven/org.codehaus.mojo/build-helper-maven-plugin/plugin-help.xml

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
