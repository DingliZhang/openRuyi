# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           apache-commons-io
Version:        2.22.0
Release:        %autorelease
Summary:        Java utilities for input and output
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-io/
VCS:            git:https://github.com/apache/commons-io.git
#!RemoteAsset:  sha256:9a8e6d731e06edb10a35e2221aeea7f539b3ff4d5b90538bf119726e72644ff4
Source0:        https://archive.apache.org/dist/commons/io/source/commons-io-%{version}-src.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
%endif

%description
Provides stream, file, and path utilities for Java applications.

%prep
%autosetup -n commons-io-%{version}-src

%build
# The bootstrap test class path predates the upstream test APIs.
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
