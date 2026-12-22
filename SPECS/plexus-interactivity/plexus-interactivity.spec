# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-interactivity
Version:        1.6.1
Release:        %autorelease
Summary:        Interactive prompts for Plexus applications
License:        MIT
URL:            https://github.com/codehaus-plexus/plexus-interactivity
VCS:            git:https://github.com/codehaus-plexus/plexus-interactivity.git
#!RemoteAsset:  sha256:d3d3651dd358c243ac7a465a62e48c7f097f5c51347dee3ada75ec3fe28cf294
Source0:        https://codeload.github.com/codehaus-plexus/plexus-interactivity/tar.gz/refs/tags/plexus-interactivity-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.jline:jline-reader)

%description
Plexus Interactivity reads user input and passwords from the terminal.
Apache Maven uses this API when creating projects from archetypes.

%prep
%autosetup -n %{name}-%{name}-%{version}
# Upstream distributes the MIT text in each source file.
sed -n '/^\/\*$/,/^ \*\/$/p' \
    plexus-interactivity-api/src/main/java/org/codehaus/plexus/components/interactivity/Prompter.java \
    | sed '1d;$d;s/^ \* \?//' > LICENSE
%pom_remove_plugin :maven-site-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
