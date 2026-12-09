# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Build plugins are declared by packages that invoke Maven with this parent.
%global __maven_requires %{nil}

Name:           velocity-master
Version:        4
Release:        %autorelease
Summary:        Parent POM for Apache Velocity projects
License:        Apache-2.0
URL:            https://velocity.apache.org/
VCS:            git:https://github.com/apache/velocity-master.git
# Use the Aliyun Maven Central mirror for downloads by the build service.
#!RemoteAsset:  sha256:3ad7be4cb560428e39448fc67b6b1e9f62886c429b6d633b07749b8638c815a8
Source0:        https://maven.aliyun.com/repository/central/org/apache/velocity/%{name}/%{version}/%{name}-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache:apache:pom:23)

Requires:       javapackages-filesystem
Requires:       mvn(org.apache:apache:pom:23)

%description
The Apache Velocity parent POM defines Maven build settings shared by
Velocity projects.

%prep
%autosetup

%build
%mvn_compat_version org.apache.velocity:velocity-master %{version}
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
