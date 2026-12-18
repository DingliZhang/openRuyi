# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           plexus-interactivity
Version:        1.3
Release:        %autorelease
Summary:        Interactive prompts for Plexus applications
License:        MIT
URL:            https://github.com/codehaus-plexus/plexus-interactivity
VCS:            git:https://github.com/codehaus-plexus/plexus-interactivity.git
#!RemoteAsset:  sha256:20451c05c96785fbf9a864679b293c194a0d5ccc51d4abcd30354ab89f065d23
Source0:        https://codeload.github.com/codehaus-plexus/plexus-interactivity/tar.gz/refs/tags/plexus-interactivity-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:16)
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
