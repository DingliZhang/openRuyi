# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           maven-antrun-plugin
Version:        3.2.0
Release:        %autorelease
Summary:        Maven plugin for running Apache Ant tasks
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-antrun-plugin/
VCS:            git:https://github.com/apache/maven-antrun-plugin.git
#!RemoteAsset:  sha256:db6eb94fff3c174cb6424401534a27ca7a7c3810f236b62a0e514bd9951d9467
Source0:        https://archive.apache.org/dist/maven/plugins/%{name}-%{version}-source-release.zip
%if %{with bootstrap}
Source1:        GeneratePluginHelp.java
%endif
BuildArch:      noarch

%if %{with bootstrap}
# JavaCC needs AntRun to build the parser generator used by Velocity.
# Velocity is required by the Maven Plugin Tools help generator.
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.0.1)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
%endif
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  unzip

%description
The Apache Maven AntRun Plugin runs Ant targets inside a Maven build.

%prep
%autosetup
%if %{with bootstrap}
# Render the template while the helpmojo goal is unavailable.
jpb=%{_datadir}/javapackages-bootstrap
cp="$jpb/maven-plugin-plugin.jar:$jpb/velocity-engine-core.jar:$jpb/commons-lang3.jar"
java -cp "$cp:$jpb/commons-io.jar:$jpb/slf4j-api.jar:$jpb/slf4j-nop.jar" \
    %{SOURCE1} > src/main/java/org/apache/maven/plugins/antrun/HelpMojo.java
%endif
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%build
# Maven 4 removes the temporary consumer POM before XMvn installs the reactor.
%mvn_build -j -f -- -Dmaven.consumer.pom=false

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
