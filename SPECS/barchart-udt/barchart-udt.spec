# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           barchart-udt
Version:        2.3.0
Release:        %autorelease
Summary:        Java bindings and NIO channels for UDP-based Data Transfer
License:        BSD-3-Clause
URL:            https://github.com/barchart/barchart-udt
VCS:            git:https://github.com/barchart/barchart-udt.git
#!RemoteAsset:  sha256:e6f1fa1aab3bb689d84b983572ca9fddb91079c0c63a942ad349fc6d02be73a3
Source0:        https://codeload.github.com/barchart/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildSystem:    maven

# The release predates the Java 7 NIO channel methods.
Patch2000:      2000-implement-nio-channel-operations.patch
# Load the native library installed by RPM.
Patch2001:      2001-use-system-udt-jni.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
Provides:       bundled(udt) = 4.10

# LibraryLoaderUDT loads the UDT implementation for Java.
%global __provides_exclude_from ^%{_libdir}/libbarchart-udt[.]so$

%description
Barchart UDT provides Java sockets and NIO channels for the UDT protocol.
It includes the Java API and a native implementation built from the UDT
and JNI sources in the same release.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1
# Assemble the bundle from the source tree without downloading platform NARs.
cp -p barchart-udt-bundle/pom.xml .
cp -a barchart-udt-core/src .
cp -a barchart-udt-bundle/src/main/java/. src/main/java/
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>com.barchart.udt</groupId><version>%{version}</version>'
%pom_xpath_remove "pom:project/pom:profiles|pom:project/pom:properties"
%pom_add_dep org.slf4j:slf4j-api
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '<extensions>true</extensions>'
%pom_add_plugin :maven-compiler-plugin . '
  <configuration>
    <compilerArgs><arg>-h</arg><arg>${project.build.directory}/include</arg></compilerArgs>
  </configuration>'
stamp=$(stat -c %%Y src/main/resources/version.properties)
sed -i -e '/projectBuildStamp/d' \
    -e 's/${project.groupId}/com.barchart.udt/g' \
    -e 's/${project.artifactId}/barchart-udt-core/g' \
    -e 's/${project.version}/%{version}/g' \
    -e 's/${projectTimeLong}/'"$stamp"'000/g' src/main/resources/version.properties

%build -a
# UDT uses the processor cycle counter on x86 and its portable clock elsewhere.
%ifarch x86_64
export CPPFLAGS=-DAMD64
%endif
%{__cxx} %{build_cxxflags} -std=gnu++11 -DLINUX $CPPFLAGS -fPIC -fno-strict-aliasing \
    -fvisibility=hidden -I%{java_home}/include -I%{java_home}/include/linux \
    -Itarget/include -Isrc/main/c++/jni -Isrc/main/c++/udt/src \
    -shared -pthread %{build_ldflags} -Wl,-z,defs -o target/libbarchart-udt.so \
    src/main/c++/jni/*.cpp src/main/c++/udt/src/*.cpp

%install -a
install -Dpm0755 target/libbarchart-udt.so %{buildroot}%{_libdir}/libbarchart-udt.so

%files -f .mfiles
%doc readme.md
%license src/main/resources/LICENCE_BARCHART.txt src/main/c++/udt/LICENSE.txt
%{_libdir}/libbarchart-udt.so

%changelog
%autochangelog
