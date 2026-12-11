# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This package supplies a parent POM. Consumers select their build plugins.
%global __maven_requires %{_bindir}/true
%global __maven_requires_opts %{nil}

Name:           felix-parent
Version:        7
Release:        %autorelease
Summary:        Parent POM for Apache Felix projects
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:430e9a0306a0aa71f0f25cbf73e3025b10fdd4f0493db9186e63e5968faab425
Source0:        https://github.com/apache/felix-dev/archive/refs/tags/felix-parent-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -f pom/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:23)

Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:23)

%description
The Apache Felix parent POM provides the Maven build settings shared by
Felix components and plugins.

%prep
%autosetup -n felix-dev-felix-parent-%{version}

%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" pom
%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='apache-rat-plugin']" pom
# This package includes the upstream licensing files directly.
%pom_xpath_remove -f "pom:build/pom:plugins/pom:plugin[pom:artifactId='ianal-maven-plugin']" pom
# The SSH Wagon extension is used to publish releases.
%pom_xpath_remove -f "pom:build/pom:extensions/pom:extension[pom:artifactId='wagon-ssh']" pom
%mvn_compat_version org.apache.felix:felix-parent %{version}

%files -f .mfiles
%doc pom/changelog.txt
%license pom/LICENSE pom/NOTICE

%changelog
%autochangelog
