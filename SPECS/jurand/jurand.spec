# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jurand
Version:        1.4.0
Release:        %autorelease
Summary:        Source editor for Java symbols
License:        Apache-2.0
URL:            https://github.com/fedora-java/jurand
#!RemoteAsset:  sha256:48ecc1a45f3378e93eb55146605308a93e681e4eb2c7a17d44726ef08a5f7dd4
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  diffutils
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  rubygem-asciidoctor

%description
Jurand edits Java source code using the language syntax. It can remove
or rename classes and members while preserving the surrounding source.

%prep
%autosetup -p1

%build
%set_build_flags
%make_build test-compile manpages

%install
install -Dpm 0755 target/bin/jurand %{buildroot}%{_bindir}/jurand
install -Dpm 0644 target/manpages/jurand.1 %{buildroot}%{_mandir}/man1/jurand.1

%check
%make_build test

%files
%doc README.adoc
%license LICENSE NOTICE
%{_bindir}/jurand
%{_mandir}/man1/jurand.1*

%changelog
%autochangelog
