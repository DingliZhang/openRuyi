# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fusesource-pom
Version:        1.12
Release:        %autorelease
Summary:        Maven parent POM shared by FuseSource projects
License:        Apache-2.0
URL:            https://github.com/fusesource/mvnplugins
VCS:            git:https://github.com/fusesource/mvnplugins.git
#!RemoteAsset:  sha256:c2ec07429085cdb2f4cb7b89a8c84a99f0921059a42e4cdac0084411df067b00
Source0:        https://codeload.github.com/fusesource/mvnplugins/tar.gz/refs/tags/%{name}-%{version}#/mvnplugins-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local

%description
This POM defines shared Maven plugin versions and settings inherited by
FuseSource projects such as HawtJNI.

%prep
%autosetup -n mvnplugins-%{name}-%{version}
cp -p fusesource-pom/pom.xml .
# The release tag still has the development suffix in this subdirectory.
%pom_xpath_set pom:project/pom:version %{version}
%pom_remove_plugin :maven-scm-plugin
%pom_xpath_remove "pom:extension[pom:artifactId='wagon-webdav-jackrabbit']"

%files -f .mfiles
%doc readme.md
%license license.txt notice.txt

%changelog
%autochangelog
