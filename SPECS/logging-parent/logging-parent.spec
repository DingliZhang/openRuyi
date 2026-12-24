# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           logging-parent
Version:        12.1.1
Release:        %autorelease
Summary:        Shared Maven parent for Apache Logging projects
License:        Apache-2.0
URL:            https://logging.apache.org/logging-parent/
VCS:            git:https://github.com/apache/logging-parent.git
#!RemoteAsset:  sha256:0ff4a6719efbda4d1f6e8364ccb24f70d14827c44ea86c473ba5fe0c782f519f
Source0:        https://codeload.github.com/apache/logging-parent/tar.gz/refs/tags/rel/%{version}#/logging-parent-rel-%{version}.tar.gz
#!RemoteAsset:  sha256:d0c57892beb3729373028e10a05991d45d79dd465c6484084e0803e0dc09fc23
Source1:        https://logging.apache.org/xml/ns/log4j-changelog-0.xsd
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dlogging.changelog.schema=file://%{SOURCE1}

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(org.apache:apache:pom:34)
BuildRequires:  mvn(org.apache.maven.plugins:maven-clean-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:xml-maven-plugin)

# The changelog profile is activated by files in the consuming project.
Requires:       mvn(org.codehaus.mojo:xml-maven-plugin)

%description
This parent supplies shared compiler, test and OSGi bundle settings for
Apache Logging projects including Log4j.

%prep
%autosetup -n logging-parent-rel-%{version}
# Retain the build and test plugins. Omit external baseline downloads,
# release reports and upstream formatting and static analysis tools.
%pom_remove_plugin :bnd-baseline-maven-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_xpath_remove "pom:configuration/pom:annotationProcessorPaths[pom:path/pom:artifactId='error_prone_core']"
%pom_xpath_remove "pom:configuration/pom:compilerArgs[pom:arg='-Xplugin:ErrorProne']"

# The parent uses the source copy of the schema. Projects inheriting
# the installed POM use the same schema from the RPM.
%pom_xpath_inject pom:project/pom:properties '
  <logging.changelog.schema>file://%{_datadir}/%{name}/log4j-changelog-0.xsd</logging.changelog.schema>'
%pom_xpath_set pom:validationSet/pom:systemId '${logging.changelog.schema}'

%install -a
install -Dpm 0644 %{SOURCE1} %{buildroot}%{_datadir}/%{name}/log4j-changelog-0.xsd

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt NOTICE.txt
%{_datadir}/%{name}/

%changelog
%autochangelog
