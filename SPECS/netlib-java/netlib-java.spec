# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netlib-java
Version:        3.2.0
Release:        %autorelease
Summary:        BLAS, LAPACK and ARPACK interfaces for the JVM
License:        MIT
URL:            https://github.com/luhenry/netlib
VCS:            git:https://github.com/luhenry/netlib.git
#!RemoteAsset:  sha256:3997c8956fd507c541d64c746f194364a3f1aab5366489f47418477ebe46efe0
Source0:        https://codeload.github.com/luhenry/netlib/tar.gz/refs/tags/v%{version}#/netlib-java-%{version}.tar.gz
BuildSystem:    maven

# Load the distribution Netlib JNI libraries.
Patch0:         2000-load-system-jni.patch
# Return from JNI when a numerical routine is unavailable.
Patch1:         2001-return-on-missing-symbols.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.sourceforge.f2j:arpack_combined_all)
BuildRequires:  python3

# The JNI libraries discover these optional backends with dlopen.
Recommends:     arpack-ng%{?_isa}
Recommends:     lapack%{?_isa}

# These JNI bridges belong to the Java backends for ARPACK, BLAS and LAPACK.
%global __provides_exclude_from ^%{_libdir}/libnetlib(arpack|blas|lapack)jni[.]so$

%description
Netlib provides Java implementations of the BLAS, LAPACK and ARPACK
numerical routines and JNI bridges for the corresponding system libraries.
It falls back to Java when the native backend is unavailable.

%prep
%autosetup -n netlib-%{version} -N
sed -i 's/[[:blank:]]*$//' generator.py
%autopatch -p1
%pom_disable_module benchmarks
%pom_disable_module test-utils
%pom_xpath_remove "pom:dependency[pom:scope='test']" blas lapack arpack
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin

# Build JNI only for the RPM target, outside the Java archives.
%pom_remove_plugin :maven-antrun-plugin . blas lapack arpack
%pom_remove_plugin :maven-resources-plugin

%build -a
for module in blas lapack arpack; do
    # Run the upstream JNI generator for each supported backend.
    python3 generator.py "$module" > "$module/src/main/native/jni.c"
    %{__cc} %{build_cflags} -fPIC -shared %{build_ldflags} \
        -I%{java_home}/include -I%{java_home}/include/linux -I"$module/target/include" \
        "$module/src/main/native/jni.c" -ldl -o "libnetlib${module}jni.so"
done

%install -a
install -Dpm 0755 -t %{buildroot}%{_libdir} libnetlib*jni.so

%files -f .mfiles
%doc README.md
%license LICENSE
%{_libdir}/libnetlibblasjni.so
%{_libdir}/libnetliblapackjni.so
%{_libdir}/libnetlibarpackjni.so

%changelog
%autochangelog
