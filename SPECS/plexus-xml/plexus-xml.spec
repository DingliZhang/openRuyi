# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-xml
Version:        4.0.4
Release:        %autorelease
Summary:        Plexus XML processing utilities
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-xml
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:f14a3027fd0692a55e9552a9844b3df9defc8f792f0996a8f057b987e5a1a87c
Source0:        %{fedora_source}/plexus-xml.tar.zst/sha512/adceaba31c0fe0def2524994bf360557f2a8f1d345c4e1c653404a67be443c3be6556b9c00d17e676402fe82c49205a66e46c86adbddf76d66d54f708e57573f/plexus-xml.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
Plexus XML processing utilities.

%prep
%autosetup -n downstream/plexus-xml -p1

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
