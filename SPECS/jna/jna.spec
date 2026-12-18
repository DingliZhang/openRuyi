# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

# The only native library ships inside a JAR. There is no separate
# installed ELF file for find-debuginfo to process.
%global debug_package %{nil}

Name:           jna
Version:        5.19.1
Release:        %autorelease
Summary:        Java interface to native shared libraries
License:        Apache-2.0 OR LGPL-2.1-or-later
URL:            https://github.com/java-native-access/jna
#!RemoteAsset:  sha256:33a9e27b5a6eaa024bb117325392d1ccba7ca63f95d201230ad7c33d60f54c23
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
# Retain the JNI resource produced by the Ant native target for this build.
Patch0:         2000-package-only-the-native-build.patch
# Preserve RPM linker flags when the native makefile sets LDFLAGS.
Patch1:         2001-honor-rpm-linker-flags.patch
# RISC-V passes by-value unions through the integer calling convention.
Patch2:         2002-pass-riscv-unions-in-integer-registers.patch

BuildRequires:  ant
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(x11)
Requires:       libffi%{?_isa}

%description
Java Native Access loads native libraries without writing JNI glue for
individual APIs. It includes a JNI dispatcher compiled for the target.

%package platform
Summary:        Platform bindings for Java Native Access
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}

%description platform
The platform package provides JNA mappings of common operating-system
types and library interfaces.

%prep
%autosetup -p1
# Use only RPM-supplied Ant and ASM and the dispatcher compiled from source.
find lib -type f -name '*.jar' -delete
ln -s "$(xmvn-resolve org.apache.ant:ant)" lib/ant.jar
ln -s "$(xmvn-resolve org.ow2.asm:asm)" lib/asm-8.0.1.jar
sed -i 's|:\$lib/asm-8.0.1.jar|:lib/asm-8.0.1.jar|' build.xml

%mvn_package net.java.dev.jna:jna-platform platform
%mvn_package net.java.dev.jna:jna-platform-jpms platform

%build
%set_build_flags
export RPM_LD_FLAGS="$LDFLAGS"
ant -nouserlib -Drelease=true -Dbuild-native=true -Ddynlink.native=true \
    "-Dcflags_extra.native=$CFLAGS" -DCC=%{__cc} '-DEXTRA_MAKE_OPTS=STRIP=/bin/true' jar platform-jar

%install
%mvn_artifact build/pom-jna.xml build/jna.jar
%mvn_artifact build/pom-jna-jpms.xml build/jna-jpms.jar
%mvn_artifact build/pom-jna-platform.xml dist/jna-platform.jar
%mvn_artifact build/pom-jna-platform-jpms.xml dist/jna-platform-jpms.jar
%mvn_install

%files -f .mfiles
%doc README.md CHANGES.md
%license LICENSE AL2.0 LGPL2.1

%files platform -f .mfiles-platform
%license LICENSE AL2.0 LGPL2.1

%changelog
%autochangelog
