# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           apache-commons-codec
Version:        1.19.0
Release:        %autorelease
Summary:        Common Java encoding and decoding APIs
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-codec/
VCS:            git:https://github.com/apache/commons-codec.git
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:e2f5437ff0a5da6ef303dec97f753c98d46afb089a21f3b5ed1e59eedb30e2c1
Source0:        %{fedora_source}/commons-codec.tar.zst/sha512/f8ec995f4af32d9d038886225b7041f07a8261fdc6b1b0e14a0ba8d8d1519076a280ba6f12bfa5fb402283533776b950885a89f819e206c92d4e5b23d77e86c2/commons-codec.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
%endif

%description
Common Java encoding and decoding APIs.

%prep
%autosetup -n downstream/commons-codec -p1

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
