# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Build plugins are declared by packages that invoke Maven with this parent.
%global __maven_requires %{nil}

Name:           apache-parent-30
Version:        30
Release:        %autorelease
Summary:        Apache Software Foundation parent POM, version %{version}
License:        Apache-2.0
URL:            https://maven.apache.org/pom/asf/
VCS:            git:https://github.com/apache/maven-apache-parent.git
#!RemoteAsset:  sha256:2af66599eefe684feb10552d1567ff23d6e8b11536bf596985b06ae047cd2da2
Source0:        https://archive.apache.org/dist/maven/pom/apache-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip

Requires:       javapackages-filesystem

%description
Version %{version} of the Apache Software Foundation parent POM. This
version installs alongside other parent versions for projects that
inherit its Maven build settings.

%prep
%autosetup -n apache-%{version}

%build
%mvn_compat_version org.apache:apache %{version}
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
