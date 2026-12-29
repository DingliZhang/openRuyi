# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           leveldbjni
Version:        1.8
Release:        %autorelease
Summary:        Java bindings for the native LevelDB library
License:        BSD-3-Clause AND Apache-2.0 AND EPL-1.0
URL:            https://github.com/fusesource/leveldbjni
VCS:            git:https://github.com/fusesource/leveldbjni.git
#!RemoteAsset:  sha256:14efb27ceeeff61c759ee9322fd16ef5462dc6a321ec19a3abe971eb91a130bd
Source0:        https://codeload.github.com/fusesource/leveldbjni/tar.gz/refs/tags/leveldbjni-%{version}#/leveldbjni-leveldbjni-%{version}.tar.gz
BuildSystem:    maven

# Use public LevelDB Slice accessors in the JNI binding.
Patch0:         2000-use-public-leveldb-slice-api.patch
# Use the LevelDB environment for background scheduling.
Patch1:         2001-schedule-background-work-through-leveldb-env.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pall
BuildOption(build):  -DskipAutogen=true
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  leveldb-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.fusesource.hawtjni:hawtjni-maven-plugin)
BuildRequires:  mvn(org.fusesource.hawtjni:hawtjni-runtime)
BuildRequires:  mvn(org.fusesource:fusesource-pom:pom:)
BuildRequires:  mvn(org.iq80.leveldb:leveldb-api)

# HawtJNI loads this bridge for the Java LevelDB API.
%global __provides_exclude_from ^%{_libdir}/libleveldbjni[.]so$

%description
LevelDB JNI provides the LevelDB Java API and native bindings in a single
Java bundle. The native library links against the system LevelDB.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1
%pom_xpath_set "pom:plugin/pom:artifactId[.='maven-hawtjni-plugin']" hawtjni-maven-plugin leveldbjni
%pom_xpath_remove "pom:goal[.='package-source']" leveldbjni
%pom_xpath_remove "pom:plugin[pom:executions/pom:execution/pom:goals/pom:goal='test-jar']" leveldbjni
%pom_remove_plugin :maven-source-plugin leveldbjni

# HawtJNI loads libleveldbjni through the system library path. Do not
# embed native binaries for other architectures in the Java bundle.
%pom_xpath_set pom:description "LevelDB Java API and bindings for the system LevelDB library" leveldbjni-all
%pom_xpath_remove "pom:dependency[starts-with(pom:artifactId,'leveldbjni-')]" leveldbjni-all
%pom_xpath_remove 'pom:instructions/*[starts-with(local-name(), "Embed-") or local-name()="Bundle-NativeCode"]' leveldbjni-all
# Include the public factory, runtime and API classes in the upstream bundle.
%pom_xpath_set pom:Private-Package 'org.fusesource.hawtjni*,org.fusesource.leveldbjni*;-split-package:=merge-first,org.iq80.leveldb*' leveldbjni-all
api_version=$(rpm -q --qf '%%{VERSION}' leveldb-api)
%pom_xpath_set pom:leveldb-api-version "$api_version"
%mvn_package :leveldbjni __noinstall

%build -a
native=leveldbjni/target/generated-sources/hawtjni/native-package/src
includes="-I%{java_home}/include -I%{java_home}/include/linux"
%{__cc} %{build_cflags} -std=gnu17 -fPIC $includes \
    -DHAVE_STDLIB_H -DHAVE_STRINGS_H -DHAVE_UNISTD_H \
    -c "$native"/{buffer,hawtjni}.c
# Match the system LevelDB library built without C++ RTTI.
%{__cxx} %{build_cxxflags} -fno-rtti -fPIC $includes \
    -DHAVE_STDLIB_H -DHAVE_STRINGS_H -DHAVE_UNISTD_H \
    -shared -pthread %{build_ldflags} -Wl,-z,defs -o libleveldbjni.so \
    "$native"/leveldbjni*.cpp buffer.o hawtjni.o -lleveldb

%install -a
install -Dpm0755 libleveldbjni.so %{buildroot}%{_libdir}/libleveldbjni.so
cp -a %{_licensedir}/hawtjni-runtime %{_licensedir}/leveldb-api .

%files -f .mfiles
%doc readme.md
%license license.txt hawtjni-runtime leveldb-api
%{_libdir}/libleveldbjni.so

%changelog
%autochangelog
