# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           swoval
Version:        2.1.12
Release:        %autorelease
Summary:        Java file tree views, caches and directory watchers
License:        MIT
URL:            https://github.com/swoval/swoval
VCS:            git:https://github.com/swoval/swoval.git
#!RemoteAsset:  sha256:f805bd3a2dcc04ca9d876d1d0e3f97935dc373d679924ec90cae8e8946bf7274
Source0:        https://codeload.github.com/swoval/swoval/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:edd270dc776d1d85dd300e415cff9e0609757d7afeb223a6b187bad5b0abe746
Source1:        https://maven.aliyun.com/repository/central/com/swoval/file-tree-views/%{version}/file-tree-views-%{version}.pom
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Swoval provides file tree traversal, change notifications and caches
for JVM applications. The POSIX directory lister uses JNI.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
ln -s files/jvm/src src
# NativeLoader first looks for the system library. Omit bundled binaries.
rm -rf src/main/resources/native
%pom_add_plugin :maven-compiler-plugin . '
  <configuration>
    <compilerArgs><arg>-h</arg><arg>target/jni</arg></compilerArgs>
  </configuration>'

%build -a
%{__cxx} %{build_cxxflags} -std=c++11 -fPIC -shared %{build_ldflags} \
    -Itarget -I%{java_home}/include -I%{java_home}/include/linux \
    src/main/native/posix/com_swoval_files_NativeDirectoryLister.cc \
    -o target/libswoval-files0.so

%install -a
install -Dpm 0755 target/libswoval-files0.so %{buildroot}%{_libdir}/libswoval-files0.so

%files -f .mfiles
%doc README.md
%license LICENSE
%{_libdir}/libswoval-files0.so

%changelog
%autochangelog
