# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit c8c559f73500d7701416393506665b91c76a842d
# Flink extracts a private JNI library from the JAR.
%global debug_package %{nil}
%global _lto_cflags %{nil}

Name:           forst
Version:        0.1.8
Release:        %autorelease
Summary:        ForSt JNI bindings for Apache Flink
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/ververica/ForSt
VCS:            git:https://github.com/ververica/ForSt.git
#!RemoteAsset:  sha256:acc49e5556b77837c78e145809e09873c8e9b151cd30af5743d106f79bb231a3
Source0:        https://codeload.github.com/ververica/ForSt/tar.gz/%{commit}#/%{name}-%{version}.tar.gz

BuildRequires:  cmake
BuildRequires:  cmake(Snappy)
BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  ninja
BuildRequires:  pkgconfig(zlib)
Requires:       libstdc++%{?_isa}
Requires:       snappy%{?_isa}
Requires:       zlib%{?_isa}

%description
ForSt extends RocksDB with compaction filters for Apache Flink. The
Java bindings load the matching native implementation from the JAR
for each Flink class loader.

%prep
%autosetup -n ForSt-%{commit}
sed 's/[$]{FORST_JAVA_VERSION}/%{version}/g' java/pom.xml.template > pom.xml

# Use the upstream JNI source list and the system compression libraries.
# The test translation units require headers generated from the test suite.
make -s -f - > jni-sources.list <<'EOF'
include src.mk
list:
	@echo $(filter-out %%_test.cc %%/testable_event_listener.cc %%/env_flink_test_suite.cc,$(JNI_NATIVE_SOURCES))
EOF
cat >> CMakeLists.txt <<'EOF'
file(READ "${PROJECT_SOURCE_DIR}/jni-sources.list" JNI_SOURCES)
separate_arguments(JNI_SOURCES UNIX_COMMAND "${JNI_SOURCES}")
target_include_directories(${ROCKSDB_STATIC_LIB} PRIVATE "$ENV{JAVA_HOME}/include" "$ENV{JAVA_HOME}/include/linux")
add_library(nativejni SHARED ${JNI_SOURCES})
target_include_directories(nativejni PRIVATE java java/forstjni "$ENV{JAVA_HOME}/include" "$ENV{JAVA_HOME}/include/linux")
target_link_libraries(nativejni PRIVATE ${ROCKSDB_STATIC_LIB})
target_link_options(nativejni PRIVATE -Wl,-z,defs,-S,--exclude-libs,ALL)
EOF

%build
export JAVA_HOME=%{java_home}
mkdir -p java/include classes
find java/src/main/java -name '*.java' | LC_ALL=C sort > sources
javac --release 8 -h java/include -d classes @sources

# GCC 15 and later no longer include fixed-width integers via <memory>.
export CXXFLAGS="%{build_cxxflags} -include cstdint"
%cmake -G Ninja -DCMAKE_POLICY_VERSION_MINIMUM=3.5     -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DROCKSDB_BUILD_SHARED=OFF     -DPORTABLE=1 -DWITH_GFLAGS=OFF -DFAIL_ON_WARNINGS=OFF     -DWITH_SNAPPY=ON -DWITH_ZLIB=ON -DWITH_TESTS=OFF     -DWITH_TOOLS=OFF -DWITH_CORE_TOOLS=OFF -DWITH_BENCHMARK_TOOLS=OFF
%cmake_build --target nativejni

# Match Environment.getJniLibraryName in the upstream loader.
%ifarch x86_64
platform=linux64
%else
platform=linux-%{_target_cpu}
%endif
cp -p %{__cmake_builddir}/libnativejni.so "classes/libforstjni-$platform.so"
jar --create --file %{name}jni.jar -C classes .
%mvn_artifact pom.xml %{name}jni.jar

%install
%mvn_install

%files -f .mfiles
%doc java/HISTORY-JAVA.md
%license LICENSE LICENSE.leveldb

%changelog
%autochangelog
