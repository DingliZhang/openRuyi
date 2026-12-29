# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hadoop-lzo
Version:        0.4.20
Release:        %autorelease
Summary:        Hadoop codecs and input formats for LZO compressed data
License:        GPL-3.0-or-later
URL:            https://github.com/twitter/hadoop-lzo
VCS:            git:https://github.com/twitter/hadoop-lzo.git
#!RemoteAsset:  sha256:dfc8b1c9debd40d8ab655681a058caf129913d7eb8e0f285c88c11446d01b69e
Source0:        https://codeload.github.com/twitter/hadoop-lzo/tar.gz/refs/tags/release-%{version}#/%{name}-%{version}.tar.gz
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  binutils
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  lzo-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hadoop:hadoop-mapreduce-client-core)
# The JNI code resolves liblzo2 through dlopen.
Requires:       lzo%{?_isa}

# GPLNativeCodeLoader loads the private Hadoop codec bridge.
%global __provides_exclude_from ^%{_libdir}/libgplcompression[.]so$

%description
Hadoop LZO provides splittable input formats, indexing utilities and
compression codecs for Hadoop. The JNI library uses the system LZO
implementation to compress and decompress data.

%prep
%autosetup -n %{name}-release-%{version}
%pom_xpath_remove "pom:dependency[pom:scope='test']"
# The original Ant tasks use javah and tools.jar. Build the two native
# translation units directly and retain the revision of the release tag.
%pom_xpath_remove pom:build
mkdir -p src/main/resources
cat > src/main/resources/build.properties <<'EOF'
build_revision=52decc77982b58949890770d22720a91adce0c3f
build_version=%{version}
EOF

%build -a
native=src/main/native/impl
soname=$(readelf -d %{_libdir}/liblzo2.so | sed -n '/(SONAME)/s/.*\[\(.*\)\].*/\1/p')
test -n "$soname"
printf '#define HADOOP_LZO_LIBRARY "%%s"\n' "$soname" > target/config.h
%{__cc} %{build_cflags} -std=gnu11 -fPIC -shared %{build_ldflags} -Wl,-z,defs \
    -Itarget -I"$native" -I%{java_home}/include -I%{java_home}/include/linux \
    "$native"/lzo/LzoCompressor.c "$native"/lzo/LzoDecompressor.c \
    -o target/libgplcompression.so -ldl

%install -a
install -Dpm 0755 target/libgplcompression.so %{buildroot}%{_libdir}/libgplcompression.so

%files -f .mfiles
%doc README.md
%license COPYING
%{_libdir}/libgplcompression.so

%changelog
%autochangelog
