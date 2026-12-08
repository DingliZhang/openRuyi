# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           plexus-cipher
Version:        2.0
Release:        %autorelease
Summary:        Cipher library for Maven settings
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-cipher
# Use the same source archive and version as the bootstrap toolchain.
#!RemoteAsset:  sha256:94fc977cde61f9d7eb5c238162e061e96ed6f346d3b1fb44508c961837176f07
Source0:        %{fedora_source}/plexus-cipher.tar.zst/sha512/90de001cdcac49a985d7ea8a71e67d5d59a47408b410b969bf98a618899b32b03f4cbbeda97f03a58af1b6699f9ca9c50097ce88987492fc92e89ab3e8d0c824/plexus-cipher.tar.zst
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
Cipher library for Maven settings.

%prep
%autosetup -n downstream/plexus-cipher -p1

%build
%mvn_build -j -- -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
