# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           felix-shell
Version:        1.4.3
Release:        %autorelease
Summary:        Apache Felix command shell bundle
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:586de2bf7bc23cd242ed5aa3560e411eee8d5fab7bfffab012187e59271a0829
Source0:        https://codeload.github.com/apache/felix-dev/tar.gz/refs/tags/org.apache.felix.shell-%{version}#/org.apache.felix.shell-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)

%description
The Apache Felix Shell bundle executes commands registered as OSGi services
and includes commands for inspecting and controlling installed bundles.

%prep
%autosetup -n felix-dev-org.apache.felix.shell-%{version}
%pom_xpath_set pom:project/pom:parent/pom:version 9
%pom_xpath_set pom:project/pom:parent/pom:relativePath ''
%pom_xpath_set pom:project/pom:packaging jar
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin :rat-maven-plugin
%pom_remove_dep org.osgi:org.osgi.compendium
%pom_add_dep org.osgi:org.osgi.service.log

# Preserve the upstream shell APIs and bundle entry point during bootstrap.
cat > bundle.mf <<'MANIFEST'
Manifest-Version: 1.0
Bundle-ManifestVersion: 2
Bundle-SymbolicName: org.apache.felix.shell
Bundle-Name: Apache Felix Shell Service
Bundle-Version: %{version}
Bundle-Activator: org.apache.felix.shell.impl.Activator
Export-Package: org.apache.felix.shell;version="1.0.0",
 org.ungoverned.osgi.service.shell;version="1.0.0"
Import-Package: org.osgi.framework;version="[1.5,2)",
 org.osgi.service.log;version="[1.3,2)",
 org.osgi.service.packageadmin;version="[1.2,2)",
 org.osgi.service.startlevel;version="[1.1,2)"
Export-Service: org.apache.felix.shell.ShellService,
 org.ungoverned.osgi.service.shell.ShellService
Import-Service: org.osgi.service.startlevel.StartLevel,
 org.osgi.service.packageadmin.PackageAdmin
MANIFEST
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

cp -p %{SOURCE1} LICENSE
cp -p src/main/appended-resources/META-INF/NOTICE NOTICE
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
