# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lujavrite
Version:        1.2.3
Release:        %autorelease
Summary:        Lua bindings for calling Java through JNI
License:        Apache-2.0
URL:            https://github.com/mizdebsk/lujavrite
#!RemoteAsset:  sha256:7a8ab005fbb8665758c90ba40fdab9d289997ff0e13bc8b47cbe230a213d9d8b
Source0:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.zst
BuildSystem:    cmake

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  pkgconfig(lua)

%description
LuJavRite embeds a Java virtual machine in Lua and calls Java methods
through JNI.

%prep -a
# LuJavRite uses JNI without AWT and builds with the headless JDK.
sed -i 's/find_package(JNI REQUIRED)/find_package(JNI REQUIRED COMPONENTS JVM)/' CMakeLists.txt

%conf -p
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"

%check -p
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"

%files
%doc README.md
%license LICENSE NOTICE
%{lua_libdir}/lujavrite.so

%changelog
%autochangelog
