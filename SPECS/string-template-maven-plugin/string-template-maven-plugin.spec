# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           string-template-maven-plugin
Version:        1.1
Release:        %autorelease
Summary:        Render StringTemplate files in Maven builds
License:        MIT
URL:            https://kevinbirch.github.io/string-template-maven-plugin/
VCS:            git:https://github.com/kevinbirch/string-template-maven-plugin.git
#!RemoteAsset:  sha256:6aca94c73672378711d767aa10dcf3ac2af0171a035e6d0f0f8a54d773491333
Source0:        https://codeload.github.com/kevinbirch/string-template-maven-plugin/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
# Upstream published the standalone license after the release.
#!RemoteAsset:  sha256:d3acf88cdd1e879b2dcdc3427b1eaa53f201dffe160ef3ba74e99b1bd48b7184
Source1:        https://raw.githubusercontent.com/kevinbirch/string-template-maven-plugin/1070f90dbc755e9c1e54039bd461776be9ed7931/LICENSE
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)
BuildRequires:  mvn(org.twdata.maven:mojo-executor)
BuildRequires:  unzip

%description
The render goal generates files from StringTemplate 4 templates using
either properties declared in the project or a Java controller.

%prep
%autosetup -n %{name}-%{name}-%{version}
cp -p %{SOURCE1} LICENSE
# The release uses the ST4 API with a pre-release artifact name.
%pom_change_dep org.antlr:stringtemplate org.antlr:ST4:4.3.4
%pom_change_dep org.sonatype.aether:aether-util org.apache.maven.resolver:maven-resolver-util:1.9.22
%pom_remove_plugin :versions-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-enforcer-plugin
sed -i -e 's/org.sonatype.aether.util.artifact.JavaScopes/org.eclipse.aether.util.artifact.JavaScopes/' \
    -e 's/1\.6/1.8/g' src/main/java/com/webguys/maven/plugin/st/Controller.java
sed -i 's/1\.6/1.8/g' pom.xml tests/pom.xml

%check
unzip -p target/%{name}-%{version}.jar META-INF/maven/plugin.xml > plugin.xml
grep -F '<goal>render</goal>' plugin.xml
grep -F '<goal>help</goal>' plugin.xml

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
