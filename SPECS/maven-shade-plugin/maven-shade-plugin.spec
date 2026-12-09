# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the plugin descriptor generator used by Maven Shade.
%bcond bootstrap 1

Name:           maven-shade-plugin
Version:        3.6.2
Release:        %autorelease
Summary:        Maven plugin for repackaging and relocating Java classes
License:        Apache-2.0
URL:            https://maven.apache.org/plugins/maven-shade-plugin/
VCS:            git:https://github.com/apache/maven-shade-plugin.git
#!RemoteAsset:  sha256:70b151f89c6e9d1d53930e9579e43c75f27bc5bddfda34311474f710253c3ef7
Source0:        https://archive.apache.org/dist/maven/plugins/maven-shade-plugin-%{version}-source-release.zip
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-resolver-provider)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
%endif
BuildRequires:  unzip
BuildRequires:  mvn(org.apache:apache-jar-resource-bundle)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugins:pom:47)
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.vafer:jdependency)

%description
The Maven Shade Plugin assembles JARs, relocates class names, and merges
resources such as service descriptors. Hadoop and Flink use it to isolate
third-party dependencies.

%prep
%autosetup

%pom_remove_plugin -r :maven-invoker-plugin
# The RPM build uses the distribution's Java toolchain and source archives.
%pom_add_plugin org.apache.maven.plugins:maven-enforcer-plugin . \
    '<executions>
       <execution><id>enforce-maven-version</id><phase>none</phase></execution>
       <execution><id>enforce-java-version</id><phase>none</phase></execution>
       <execution><id>enforce-bytecode-version</id><phase>none</phase></execution>
       <execution><id>ensure-no-container-api</id><phase>none</phase></execution>
     </executions>'
%pom_add_plugin org.apache.maven.plugins:maven-checkstyle-plugin . \
    '<executions><execution><id>checkstyle-check</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . \
    '<executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/maven-shade-plugin-%{version}.jar > target/plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' target/plugin-contents
grep -Fx 'org/apache/maven/plugins/shade/mojo/ShadeMojo.class' target/plugin-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
