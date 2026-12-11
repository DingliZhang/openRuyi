# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.5.7-6
%global zstd_version 1.5.7
%global debug_package %{nil}
%ifarch x86_64
%global java_arch amd64
%else
%global java_arch %{_target_cpu}
%endif
%global native_resource linux/%{java_arch}/libzstd-jni-%{upstream_version}.so

Name:           zstd-jni
Version:        1.5.7.6
Release:        %autorelease
Summary:        JNI bindings for Zstandard compression
License:        BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/luben/zstd-jni
VCS:            git:https://github.com/luben/zstd-jni.git
#!RemoteAsset:  sha256:ff3a5989d1e0f0b51aa3087e276080be97679d0ace64c6f9c195116a5fcd6d28
Source0:        https://codeload.github.com/luben/zstd-jni/tar.gz/refs/tags/v%{upstream_version}#/%{name}-%{upstream_version}.tar.gz
#!RemoteAsset:  sha256:794d9b995ed59165c54243dcc73fe9483d7fe1af7fb80fcd89a5ae5b693f3eb7
Source1:        https://maven.aliyun.com/repository/central/com/github/luben/zstd-jni/%{upstream_version}/zstd-jni-%{upstream_version}.pom
Source2:        ZstdSmoke.java

BuildSystem:    maven
# Adapt the release POM to build the Java 8 classes, JPMS descriptor, and OSGi metadata.
# Downstream for https://github.com/luben/zstd-jni/blob/v1.5.7-6/build.sbt
Patch2000:      2000-build-release-jar-with-maven.patch
# Match the release symbol visibility and retain RPM linker flags.
# Downstream for https://github.com/luben/zstd-jni/blob/v1.5.7-6/CMakeLists.txt
Patch2001:      2001-configure-linux-jni-library.patch

# The upstream property tests require the Scala test stack. Exercise the JNI
# round trip and its upstream legacy-frame fixtures in check.
BuildOption(build):  -fj -- -Dnative.arch=%{java_arch} -Dbundle.version=%{version}

BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  java-25-openjdk-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

# The native library is inside the JAR. Retain the pinned Zstandard source for
# the JNI binding's static-linking-only APIs and v0.4 frame support.
Requires:       glibc%{?_isa}
Provides:       bundled(zstd) = %{zstd_version}

%description
Java bindings and a native Linux library for Zstandard compression.

%prep
# The release POM is published separately by sbt. Stage it before applying the
# Maven build configuration.
%autosetup -n %{name}-%{upstream_version} -N
cp -p %{SOURCE1} pom.xml
%autopatch -p1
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

%check
jarfile=target/%{name}-%{upstream_version}.jar
jar tf "$jarfile" | grep -Fx '%{native_resource}'
jar --describe-module --file "$jarfile" | grep -F 'com.github.luben.zstd_jni@%{upstream_version}'
javac --module-path "$jarfile" --add-modules com.github.luben.zstd_jni -d target/check %{SOURCE2}
java -Xcheck:jni --module-path "$jarfile" --add-modules com.github.luben.zstd_jni \
    --enable-native-access=com.github.luben.zstd_jni -cp target/check ZstdSmoke %{upstream_version}

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-Zstandard

%changelog
%autochangelog
