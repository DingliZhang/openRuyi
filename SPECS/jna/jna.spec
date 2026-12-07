# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jna_libdir %{_libdir}/jna
%global __provides_exclude_from ^%{jna_libdir}/libjnidispatch[.]so$
%global jna_ant_options -Drelease=true -Djavac.release=17 -Ddynlink.native=true -DCC=%{__cc} -Dmake.OPTS=STRIP=:

Name:           jna
Version:        5.19.1
Release:        %autorelease
Summary:        Java Native Access library
License:        Apache-2.0 OR LGPL-2.1-or-later
URL:            https://github.com/java-native-access/jna
VCS:            git:https://github.com/java-native-access/jna.git
#!RemoteAsset:  sha256:33a9e27b5a6eaa024bb117325392d1ccba7ca63f95d201230ad7c33d60f54c23
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

# Search the RPM's private directory for the JNI library.
Patch2000:      2000-use-packaged-native-dispatch-library.patch
# Pass the distribution linker flags into the native build.
Patch2001:      2001-honor-rpm-linker-flags.patch

# RISC-V psABI fix for by-value unions and aggregates containing unions.
Patch2002:      2002-pass-riscv-unions-in-integer-registers.patch

BuildRequires:  ant
BuildRequires:  gcc
BuildRequires:  hamcrest
BuildRequires:  java-devel
BuildRequires:  junit
BuildRequires:  libffi-devel
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(x11)

Requires:       java-headless

%description
Java Native Access lets Java programs call functions in shared libraries.
The package includes the Java API and its native dispatch library, built
against the system libffi.

%package        platform
Summary:        Platform API mappings for Java Native Access
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}

%description    platform
This package provides Java mappings for platform libraries and data
types, using Java Native Access.

%prep
%autosetup -p1
sed -i 's|@JNA_LIBDIR@|%{jna_libdir}|' src/com/sun/jna/Native.java
ln -sf %{_datadir}/ant/lib/ant.jar lib/ant.jar
ln -sf %{_datadir}/java/junit.jar lib/junit.jar
ln -sf %{_datadir}/java/hamcrest.jar lib/hamcrest-core-1.3.jar

%build
%set_build_flags
export RPM_LD_FLAGS="$LDFLAGS"
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
ant -nouserlib %{jna_ant_options} "-Dcflags_extra.native=$CFLAGS" native jar platform-jar

%install
install -Dpm 0644 build/jna-min.jar %{buildroot}%{_datadir}/java/jna-%{version}.jar
install -Dpm 0644 dist/jna-platform.jar %{buildroot}%{_datadir}/java/jna-platform-%{version}.jar
ln -s jna-%{version}.jar %{buildroot}%{_datadir}/java/jna.jar
ln -s jna-platform-%{version}.jar %{buildroot}%{_datadir}/java/jna-platform.jar
install -Dpm 0755 build/native-*/libjnidispatch.so %{buildroot}%{jna_libdir}/libjnidispatch.so

%check
%set_build_flags
export RPM_LD_FLAGS="$LDFLAGS"
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
# Use a UTF-8 filesystem encoding for the Unicode library-name test.
LC_ALL=C.UTF-8 ant -nouserlib %{jna_ant_options} "-Dcflags_extra.native=$CFLAGS" -Dheadless=true test
java --enable-native-access=ALL-UNNAMED -Djna.noclasspath=true \
    -Djna.boot.library.path=%{buildroot}%{jna_libdir} -jar %{buildroot}%{_datadir}/java/jna.jar

%files
%doc README.md CHANGES.md
%license LICENSE AL2.0 LGPL2.1
%{_datadir}/java/jna-%{version}.jar
%{_datadir}/java/jna.jar
%dir %{jna_libdir}
%{jna_libdir}/libjnidispatch.so

%files platform
%license LICENSE AL2.0 LGPL2.1
%{_datadir}/java/jna-platform-%{version}.jar
%{_datadir}/java/jna-platform.jar

%changelog
%autochangelog
