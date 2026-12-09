# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           exec-maven-plugin
Version:        3.1.0
Release:        %autorelease
Summary:        Maven plugin for executing system and Java programs
License:        Apache-2.0
URL:            https://www.mojohaus.org/exec-maven-plugin/
VCS:            git:https://github.com/mojohaus/exec-maven-plugin.git
#!RemoteAsset:  sha256:9b0500dc0dc1f6d5d53d1f1541b38d8d320bd795d211a126b868353b40294ec1
Source0:        https://maven.aliyun.com/repository/central/org/codehaus/mojo/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.commons:commons-exec)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
The Exec Maven plugin executes system commands and Java programs as part of
a Maven build.

%prep
%autosetup -n %{name}-%{version}
%pom_remove_parent
sed -i 's/catch ( IOException x )/catch ( RuntimeException x )/' src/main/java/org/codehaus/mojo/exec/ExecMojo.java
sed -i '0,/  <artifactId>exec-maven-plugin<\/artifactId>/s//  <groupId>org.codehaus.mojo<\/groupId>\n  <artifactId>exec-maven-plugin<\/artifactId>/' pom.xml
%pom_xpath_set pom:properties/pom:mavenVersion 3.9.11
%pom_change_dep :maven-plugin-annotations org.apache.maven.plugin-tools:maven-plugin-annotations:3.9.0
%pom_change_dep :plexus-utils org.codehaus.plexus:plexus-utils:3.5.1
%pom_change_dep :plexus-component-annotations org.codehaus.plexus:plexus-component-annotations:2.2.0
%pom_change_dep :commons-exec org.apache.commons:commons-exec:1.4.0
for dep in junit:junit org.apache.maven.plugin-testing:maven-plugin-testing-harness org.apache.maven:maven-compat org.codehaus.plexus:plexus-interpolation org.mockito:mockito-core org.slf4j:slf4j-simple; do
    %pom_remove_dep "$dep" || true
done
for plugin in org.codehaus.mojo:animal-sniffer-maven-plugin org.codehaus.plexus:plexus-component-metadata org.apache.maven.plugins:maven-dependency-plugin org.codehaus.gmaven:gmaven-plugin org.apache.maven.plugins:maven-invoker-plugin org.codehaus.mojo:mrm-maven-plugin org.apache.maven.plugins:maven-enforcer-plugin org.apache.maven.plugins:maven-toolchains-plugin; do
    %pom_remove_plugin "$plugin" || true
done
rm -rf src/test src/it src/it-repo

%build
%mvn_build -j -f -- -Dmaven.compiler.release=8

%install
%mvn_install
%mvn_compat_version org.codehaus.mojo:%{name} 1.3.1 %{version}

%check
jar tf target/%{name}-%{version}.jar | grep -Fx 'org/codehaus/mojo/exec/ExecMojo.class'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
