# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           byaccj
Version:        1.15
Release:        %autorelease
Summary:        Berkeley Yacc parser generator with Java support
License:        LicenseRef-openRuyi-Public-Domain
URL:            https://byaccj.sourceforge.net/
# VCS: No VCS link available
#!RemoteAsset:  sha256:4d6ba21fa5bc4ec4b1be9eb6e6efbb367eb6df2577fd0eaff60be9c6614f6609
Source0:        https://downloads.sourceforge.net/project/byaccj/byaccj/%{version}/byaccj%{version}_src.tar.gz
Source1:        PACKAGE-LICENSING
# Submitted upstream at https://sourceforge.net/p/byaccj/patches/5/.
Patch0:         2000-include-unistd-for-unlink.patch
# Adapt the Debian change to retain the file descriptor for writing.
# https://sources.debian.org/patches/byacc-j/1.15-2/main-mktemp-security.patch/
Patch1:         2001-create-parser-files-with-mkstemp.patch

BuildRequires:  gcc
BuildRequires:  make

%description
BYACC/J extends Berkeley Yacc to generate parsers in Java as well as C.

%prep
%autosetup -n byaccj%{version} -p1
cp -p %{SOURCE1} PACKAGE-LICENSING
chmod a-x docs/* src/*
# Use the distributor linker flags in place of the macOS SDK flags.
sed -i 's|-arch i386 -isysroot /Developer/SDKs/MacOSX10.4u.sdk -mmacosx-version-min=10.4|$(LDFLAGS)|' \
    src/Makefile

%build
%make_build -C src yacc \
    CFLAGS="%{optflags} -ansi -D_DEFAULT_SOURCE" \
    LDFLAGS="%{build_ldflags}"

%install
install -Dpm 0755 src/yacc %{buildroot}%{_bindir}/byaccj

%check
mkdir -p parser-check
cd parser-check
../src/yacc -J ../docs/tf.y
test -s Parser.java

%files
%doc docs/ACKNOWLEDGEMEN docs/yacc.cat src/README
%license PACKAGE-LICENSING
%{_bindir}/byaccj

%changelog
%autochangelog
