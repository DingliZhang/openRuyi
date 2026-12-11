# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bundles_only 1

Name:           apache-resource-bundles
Version:        1.8
Release:        %autorelease
Summary:        License and release templates for Apache Maven projects
License:        Apache-2.0
URL:            https://maven.apache.org/apache-resource-bundles/
VCS:            git:https://github.com/apache/maven-apache-resources.git
#!RemoteAsset:  sha256:1d34de37521aa505d18b379091785d0e7f9c8537274c0f85b814eacb732ac18a
Source0:        https://archive.apache.org/dist/maven/resources/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

%if %{with bundles_only}
BuildOption(build):  -j -- -pl :apache-jar-resource-bundle,:apache-jar-txt-resource-bundle,:apache-incubator-disclaimer-resource-bundle,:apache-license-header-resource-bundle -am
%else
BuildOption(build):  -j
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-remote-resources-plugin)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:47)
BuildRequires:  unzip
%if %{without bundles_only}
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-verifier)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
%endif

%description
Apache Maven projects use these reusable resource bundles to generate
licenses, notices, and release archives.

%prep
%autosetup

# Preserve the older group ID used by ASF parent POMs and Maven projects.
%mvn_alias :apache-jar-resource-bundle org.apache:

%check
jar tf jar/target/apache-jar-resource-bundle-%{version}.jar > jar/target/bundle-contents
grep -Fx 'META-INF/maven/remote-resources.xml' jar/target/bundle-contents
grep -Fx 'META-INF/LICENSE.vm' jar/target/bundle-contents
grep -Fx 'META-INF/NOTICE.vm' jar/target/bundle-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
