# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.6.0-2
%global zstd_version 1.6.0
%global debug_package %{nil}
%ifarch x86_64
%global java_arch amd64
%else
%global java_arch %{_target_cpu}
%endif
%global native_resource linux/%{java_arch}/libzstd-jni-%{upstream_version}.so

Name:           zstd-jni
Version:        1.6.0.2
Release:        %autorelease
Summary:        JNI bindings for Zstandard compression
License:        BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/luben/zstd-jni
VCS:            git:https://github.com/luben/zstd-jni.git
#!RemoteAsset:  sha256:9047686b34e77323b6951f2e751dba32baccab6c2798054b8a1e76c91dd6c80b
Source0:        https://codeload.github.com/luben/zstd-jni/tar.gz/refs/tags/v%{upstream_version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:ae073de6e0037919433613b3506908dd37a8cde42332d690f5dc38a49c13e1c5
Source1:        https://maven.aliyun.com/repository/central/com/github/luben/zstd-jni/%{upstream_version}/zstd-jni-%{upstream_version}.pom

BuildSystem:    maven
BuildOption(build):  -f
# Adapt the release POM to build the Java 8 classes, JPMS descriptor, and OSGi metadata.
# Downstream for https://github.com/luben/zstd-jni/blob/v1.6.0-2/build.sbt
Patch2000:      2000-build-release-jar-with-maven.patch
# Match the release symbol visibility and retain RPM linker flags.
# Downstream for https://github.com/luben/zstd-jni/blob/v1.6.0-2/CMakeLists.txt
Patch2001:      2001-configure-linux-jni-library.patch

# The upstream property tests require the Scala test stack.
BuildOption(build):  -fj
BuildOption(build):  --
BuildOption(build):  -Dnative.arch=%{java_arch}
BuildOption(build):  -Dbundle.version=%{version}

BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.jetbrains:annotations)

# The native library is inside the JAR. Retain the pinned Zstandard source for
# the JNI binding's static-linking-only APIs.
Requires:       glibc%{?_isa}
Provides:       bundled(zstd) = %{zstd_version}

%description
Java bindings and a native Linux library for Zstandard compression.

%prep
# The release POM is published separately by sbt. Stage it before applying the
# Maven build configuration.
%autosetup -n zstd-jni-%{upstream_version} -N
cp -p %{SOURCE1} pom.xml
%autopatch -p1

%ifarch riscv64
# On RISC-V the FFM stream calls can fail with "Parameter is out of bound"
# after JIT compilation, with both heap and direct buffers. Keep the upstream
# JNI implementation and module descriptor until both stream paths pass.
%pom_xpath_remove "pom:execution[pom:id='compile-ffm']"
%endif

sed -i "s/@ZSTD_JNI_VERSION@/$(cat version)/" src/main/java/com/github/luben/zstd/util/ZstdVersion.java
cp -p src/main/native/LICENSE LICENSE-Zstandard
%mvn_alias com.github.luben:zstd-jni:jar::%{upstream_version} com.github.luben:zstd-jni:jar:linux_%{java_arch}:%{upstream_version}

%build -p
export JAVA_HOME=%{java_home}
cmake -S . -B target/native -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_C_FLAGS="%{optflags}" -DCMAKE_SHARED_LINKER_FLAGS="%{build_ldflags}"
cmake --build target/native --parallel %{_smp_build_ncpus}
install -D -m755 target/native/libzstd-jni-%{upstream_version}.so target/classes/%{native_resource}
%{__strip} --strip-unneeded target/classes/%{native_resource}

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-Zstandard

%changelog
%autochangelog
