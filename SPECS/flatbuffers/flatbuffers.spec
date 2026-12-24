# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond java 1

Name:           flatbuffers
Version:        25.12.19
Release:        %autorelease
Summary:        Memory efficient serialization library
License:        Apache-2.0
URL:            https://github.com/google/flatbuffers
#!RemoteAsset:  sha256:f81c3162b1046fe8b84b9a0dbdd383e24fdbcf88583b9cb6028f90d04d90696a
Source0:        https://github.com/google/flatbuffers/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DFLATBUFFERS_BUILD_SHAREDLIB=ON
BuildOption(conf):  -DFLATBUFFERS_BUILD_FLATLIB=OFF
BuildOption(conf):  -DFLATBUFFERS_BUILD_FLATC=ON
BuildOption(conf):  -DFLATBUFFERS_BUILD_TESTS=ON

BuildRequires:  cmake
BuildRequires:  gcc-c++
%if %{with java}
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
%endif
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  pyproject-rpm-macros

%description
FlatBuffers is a cross platform serialization library architected for maximum
memory efficiency.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Development headers and libraries for flatbuffers.

%if %{with java}
%package        java
Summary:        FlatBuffers runtime library for Java
BuildArch:      noarch

%description    java
Java classes for reading and building FlatBuffers, including the reflection
schema used by the FlatBuffers compiler.
%endif

%package     -n python-flatbuffers
Summary:        FlatBuffers serialization format for Python
BuildArch:      noarch
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       python3-%{name}
%python_provide python3-%{name}

%description -n python-flatbuffers
Python runtime library for Flatbuffers.

%prep -a
%if %{with java}
%pom_remove_plugin :maven-source-plugin java
%pom_remove_plugin :maven-javadoc-plugin java
%pom_remove_plugin :nexus-staging-maven-plugin java
%pom_remove_plugin :maven-gpg-plugin java
%pom_remove_plugin :maven-release-plugin java
%endif

%generate_buildrequires
cd python
%pyproject_buildrequires

%build -a
%if %{with java}
# Generate the Java reflection classes with the compiler from this build.
rm -r java/src/main/java/com/google/flatbuffers/reflection
%{__cmake_builddir}/flatc --no-prefix --java --java-package-prefix com.google.flatbuffers \
    -o java/src/main/java reflection/reflection.fbs
pushd java
%mvn_build -j -f
popd
%endif

export VERSION='%{version}'
cd python
%pyproject_wheel

%install -a
%if %{with java}
pushd java
%mvn_install
popd
%endif

cd python
%pyproject_install
%pyproject_save_files flatbuffers

%files
%license LICENSE
%{_libdir}/libflatbuffers.so.*
%{_bindir}/flatc

%files devel
%{_includedir}/flatbuffers/
%{_libdir}/libflatbuffers.so
%{_libdir}/cmake/flatbuffers/
%{_libdir}/pkgconfig/flatbuffers.pc

%if %{with java}
%files java -f java/.mfiles
%license LICENSE
%endif

%files -n python-flatbuffers -f %{pyproject_files}
%license LICENSE

%changelog
%autochangelog
