# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-testing
# Plugin Tools 3.9 uses the javax.inject extension. Later releases require
# Guice 6 for combined Jakarta and javax injection.
Version:        1.1.0
Release:        %autorelease
Summary:        JUnit Jupiter extension for testing Plexus components
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-testing
VCS:            git:https://github.com/codehaus-plexus/plexus-testing.git
#!RemoteAsset:  sha256:190699e550d70a2e06032faeb487ea6a3dcf9e9946585d96de5b0ed75c473c5a
Source0:        https://codeload.github.com/codehaus-plexus/plexus-testing/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:8)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Plexus Testing creates a container and injects components into JUnit
Jupiter tests through the PlexusTest extension.

%prep
%autosetup -n %{name}-%{name}-%{version}

# Guice 5 provides the normal archive without a separate no_aop classifier.
%pom_xpath_remove "pom:dependency[pom:artifactId='guice']/pom:classifier"
# Sisu uses InterpolationFilterReader when creating the test container.
%pom_add_dep org.codehaus.plexus:plexus-utils
%pom_add_dep javax.inject:javax.inject::test

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
