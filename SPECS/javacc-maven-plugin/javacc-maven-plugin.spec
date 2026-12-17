# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javacc-maven-plugin
Version:        3.2.0
Release:        %autorelease
Summary:        Maven plugin for processing JavaCC grammars
License:        Apache-2.0
URL:            https://www.mojohaus.org/javacc-maven-plugin/
VCS:            git:https://github.com/mojohaus/%{name}.git
#!RemoteAsset:  sha256:6b7632943f6f1936f06e5f6e53dda652de0932a19d8f1ddc27135788d9736145
Source0:        https://codeload.github.com/mojohaus/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-sink-api)
BuildRequires:  mvn(org.apache.maven.doxia:doxia-site-renderer)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-api)
BuildRequires:  mvn(org.apache.maven.reporting:maven-reporting-impl)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4.0.2)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
# Standalone JJDoc reports load the default skin at runtime.
Requires:       mvn(org.apache.maven.skins:maven-default-skin)

%description
This Maven plugin generates parsers and syntax trees with JavaCC and
JJTree. The JJDoc goal produces grammar documentation. Projects using
the JTB goals must supply edu.ucla.cs.compilers:jtb as a plugin
dependency.

%prep
%autosetup -n %{name}-%{name}-%{version}
install -pm 0644 %{SOURCE1} LICENSE
# The two JTB goals locate the external tool through the plugin class
# loader. Leave the choice of JTB to projects using those goals.
%pom_remove_dep edu.ucla.cs.compilers:jtb
# The Invoker suite builds separate projects in a private repository.
%pom_remove_plugin :maven-invoker-plugin
# Keep the parent formatter out of the packaging build.
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . '
  <executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'

# Maven Reporting 3 calls getOutputName(), which delegates to getOutputPath().
# Only Reporting 4 declares getOutputPath() in the interface.
sed -i '/@see .*MavenReport#getOutputPath()/,/String getOutputPath()/ { /@Override/d; }' \
    src/main/java/org/codehaus/mojo/javacc/JJDocMojo.java

%files -f .mfiles
%license LICENSE src/main/resources/NOTICE

%changelog
%autochangelog
