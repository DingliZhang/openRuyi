# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jattach
Version:        2.2
Release:        %autorelease
Summary:        Native dynamic attach utility for the JVM
License:        Apache-2.0
URL:            https://github.com/jattach/jattach
VCS:            git:https://github.com/jattach/jattach.git
#!RemoteAsset:  sha256:dc29ebb4fe795a026698fd77d04072cfb39295276a541cfc5e77d20b1509a1cf
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

%description
jattach uses the Dynamic Attach mechanism to inspect a running JVM.
It can retrieve thread dumps, heap information, and JVM properties
from the target process.

%prep
%autosetup

%build
%set_build_flags
mkdir -p build
%make_build CC="%{__cc}" build/jattach

%install
install -Dpm 0755 build/jattach %{buildroot}%{_bindir}/jattach

%check
status=0
usage=$(%{buildroot}%{_bindir}/jattach) || status=$?
test "$status" -eq 1
case "$usage" in
    *"Usage: jattach <pid> <cmd> [args ...]"*) ;;
    *) exit 1 ;;
esac

%files
%doc README.md
%license LICENSE
%{_bindir}/jattach

%changelog
%autochangelog
