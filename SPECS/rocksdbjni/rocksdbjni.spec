# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rocksdbjni
Version:        10.5.1
Release:        %autorelease
Summary:        Java bindings for the system RocksDB library
License:        (GPL-2.0-only OR Apache-2.0) AND BSD-3-Clause
URL:            https://github.com/facebook/rocksdb
VCS:            git:https://github.com/facebook/rocksdb.git
#!RemoteAsset:  sha256:7ec942baab802b2845188d02bc5d4e42c29236e61bcbc08f5b3a6bdd92290c22
Source0:        https://codeload.github.com/facebook/rocksdb/tar.gz/refs/tags/v%{version}#/rocksdb-v%{version}.tar.gz
Patch0:         2000-match-generated-jni-declarations.patch
Patch1:         2001-align-java-options-with-rocksdb.patch
Patch2:         2002-keep-live-file-metadata-as-values.patch
BuildSystem:    maven
BuildOption(build):  -j -f -- -Dmaven.compiler.release=8

BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local
# The JNI sources use the matching release's internal C++ headers.
BuildRequires:  rocksdb-devel = %{version}
Requires:       rocksdb%{?_isa} = %{version}

%description
RocksJava provides Java access to the RocksDB key-value store.
The JNI binding links to the distribution's shared RocksDB library.

%prep
%autosetup -n rocksdb-%{version} -p1
# Expand the version in the release template before invoking Maven.
sed 's/[$]{ROCKSDB_JAVA_VERSION}/%{version}/g' java/pom.xml.template > pom.xml
ln -s java/src src
%pom_remove_plugin :groovy-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '
    <compilerArgs><arg>-h</arg><arg>java/include</arg></compilerArgs>'

%build -p
mkdir -p java/include

%build -a
# Use the upstream JNI source list without the four test-only translation units.
cat > jni.mk <<'EOF'
include src.mk
objects := $(filter-out %%_test.o java/rocksjni/testable_event_listener.o,$(JNI_NATIVE_SOURCES:.cc=.o))
librocksdbjni.so: $(objects)
	$(CXX) $(LDFLAGS) -shared -Wl,-z,defs -o $@ $^ -lrocksdb
EOF
%make_build -f jni.mk CXXFLAGS="%{build_cxxflags} -std=c++20 -DNDEBUG -fPIC" \
    CPPFLAGS="-I. -Ijava -Ijava/rocksjni -I%{java_home}/include -I%{java_home}/include/linux \
    -DROCKSDB_PLATFORM_POSIX -DROCKSDB_LIB_IO_POSIX -DOS_LINUX -DROCKSDB_USE_RTTI" \
    LDFLAGS="%{build_ldflags}"

%install -a
install -Dpm 0755 librocksdbjni.so %{buildroot}%{_libdir}/librocksdbjni.so

%files -f .mfiles
%doc java/HISTORY-JAVA.md
%license COPYING LICENSE.Apache LICENSE.leveldb
%{_libdir}/librocksdbjni.so

%changelog
%autochangelog
