# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond java 1

%global profiler_home %{_libdir}/async-profiler
%global __provides_exclude_from ^%{profiler_home}/lib/libasyncProfiler[.]so$

Name:           async-profiler
Version:        4.6
Release:        %autorelease
Summary:        Low-overhead sampling profiler for the JVM
License:        Apache-2.0
URL:            https://github.com/async-profiler/async-profiler
VCS:            git:https://github.com/async-profiler/async-profiler.git
#!RemoteAsset:  sha256:f1c8d0a1afac4330d1b4d1bc911874516bc06109d1f5c87d2ff699d9ef4b39cb
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  binutils
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  make
%if %{with java}
BuildRequires:  maven-local
%endif
Requires:       java-headless

%patchlist
# Downstream fix for R_RISCV_64 import relocations in .rela.dyn.
2000-Resolve-imports-from-rela-dyn-on-RISC-V.patch
# Downstream support for HotSpot VMStructs stack walking on RISC-V.
2001-Fix-VMStructs-stack-walking-on-RISC-V.patch
# Downstream support for DWARF stack unwinding on RISC-V.
2002-Enable-DWARF-unwinding-on-RISC-V.patch
# Fall back to dynamic symbols when .symtab has no usable entries.
2003-Fall-back-to-dynsym-for-empty-ELF-symbol-tables.patch
# Give the self-process test a measurable resident set on large Linux hosts.
2004-populate-rss-for-self-process-test.patch

%description
Async-profiler is a sampling profiler for JVM applications. It can profile
CPU use, allocations, and lock contention, and collect mixed Java and native
stacks. The package includes the asprof launcher, its profiler agent, and
jfrconv for converting JDK Flight Recorder files to flame graphs, collapsed
stacks, and other profiling formats.

%package        devel
Summary:        C development files for async-profiler
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header for the async-profiler C API.

%if %{with java}
%package        java
Summary:        Java interface to the async-profiler agent
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    java
The Java API allows applications to start, stop and control a recording
using the matching system profiler library.
%endif

%prep
%autosetup -p1
%if %{with java}
# The build uses JAVA_HOME directly. Discard the precompiled locator.
rm JavaHome.class
# Keep an explicit library path or a preloaded agent in preference to
# the system default. The API JAR does not embed any native libraries.
sed -i 's|System.getProperty("one.profiler.libraryPath")|System.getProperty("one.profiler.libraryPath", "%{profiler_home}/lib/libasyncProfiler.so")|' \
    src/api/one/profiler/AsyncProfiler.java
%endif

%build
%set_build_flags
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
%make_build CC="%{__cc}" CXX="%{__cxx}" STRIP=: \
    CFLAGS_EXTRA="$CFLAGS $LDFLAGS" CXXFLAGS_EXTRA="$CXXFLAGS $LDFLAGS"

%install
# asprof resolves the agent relative to the executable's real path.
install -Dpm 0755 build/bin/asprof %{buildroot}%{profiler_home}/bin/asprof
install -Dpm 0755 build/lib/libasyncProfiler.so %{buildroot}%{profiler_home}/lib/libasyncProfiler.so
install -Dpm 0755 build/bin/jfrconv %{buildroot}%{_bindir}/jfrconv
install -Dpm 0644 build/include/asprof.h %{buildroot}%{_includedir}/asprof.h
ln -rs %{buildroot}%{profiler_home}/bin/asprof %{buildroot}%{_bindir}/asprof

%if %{with java}
%mvn_artifact pom.xml build/jar/async-profiler.jar
%mvn_install
%endif

%check
%set_build_flags
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
# The assembly test fixtures do not need executable stacks.
%make_build test-cpp CC="%{__cc}" CXX="%{__cxx}" LD="%{_bindir}/ld.bfd -z noexecstack" \
    CFLAGS_EXTRA="$CFLAGS $LDFLAGS" CXXFLAGS_EXTRA="$CXXFLAGS $LDFLAGS"
%{buildroot}%{_bindir}/asprof --version
%{buildroot}%{_bindir}/jfrconv --help

%files
%doc README.md docs/
%license LICENSE
%{_bindir}/asprof
%{_bindir}/jfrconv
%{profiler_home}/

%files devel
%{_includedir}/asprof.h

%if %{with java}
%files java -f .mfiles
%license LICENSE
%endif

%changelog
%autochangelog
