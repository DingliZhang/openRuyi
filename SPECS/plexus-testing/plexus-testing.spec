# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-testing
# Plugin Tools 3.9 uses the javax.inject extension. Later releases require
# Guice 6 for combined Jakarta and javax injection.
Version:        2.3.0
Release:        %autorelease
Summary:        JUnit Jupiter extension for testing Plexus components
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-testing
VCS:            git:https://github.com/codehaus-plexus/plexus-testing.git
#!RemoteAsset:  sha256:8dd8eeaf0be4e18c0ada1ff48e842aa7463a5e2ac75ee2d755db9c5161172041
Source0:        https://codeload.github.com/codehaus-plexus/plexus-testing/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava:33.8.0-jre)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils:4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)

%description
Plexus Testing creates a container and injects components into JUnit
Jupiter tests through the PlexusTest extension.

%prep
%autosetup -n %{name}-%{name}-%{version}

# Guice 5 provides the normal archive without a separate no_aop classifier.
%pom_xpath_remove "pom:dependency[pom:artifactId='guice']/pom:classifier"
# Sisu uses InterpolationFilterReader when creating the test container.

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
