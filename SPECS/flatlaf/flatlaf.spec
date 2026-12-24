# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           flatlaf
Version:        3.8
Release:        %autorelease
Summary:        Look and feel for Swing applications
License:        Apache-2.0
URL:            https://github.com/JFormDesigner/FlatLaf
VCS:            git:https://github.com/JFormDesigner/FlatLaf.git
#!RemoteAsset:  sha256:4458da8071d1fa0cbc59f98e10050c79c1184e611418597c8d9bd2a6c55b32da
Source0:        https://codeload.github.com/JFormDesigner/FlatLaf/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:af479367db465c8a8c480ab497791a85b9f8f88ffec6d19bef019578c4867dae
Source1:        https://maven.aliyun.com/repository/central/com/formdev/flatlaf/%{version}/flatlaf-%{version}.pom
#!RemoteAsset:  sha256:0b5a03476667ea37a73414c0cbb236974c68c34bf92c758e6f885069c063e057
Source2:        https://maven.aliyun.com/repository/central/com/formdev/flatlaf-extras/%{version}/flatlaf-extras-%{version}.pom

BuildRequires:  gcc-c++
BuildRequires:  java-devel
BuildRequires:  java-openjdk
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.weisj:jsvg)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(x11)

# The JVM loads this library from the package's private directory.
%global __provides_exclude_from ^%{_libdir}/flatlaf/libflatlaf-linux-.*[.]so$

%description
FlatLaf provides light and dark themes and high DPI support for Swing.
The extras module supplies SVG icons and additional components.

%package native
Summary:        GTK and X11 integration for FlatLaf
# OpenJDK ships libjawt.so privately in its desktop runtime and does not
# expose the SONAME as a system library capability.
%global __requires_exclude ^libjawt[.]so[(]
Requires:       java-openjdk
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description native
Native support for window controls and GTK dialogs in FlatLaf applications.

%prep
%autosetup -n FlatLaf-%{version}
# Build the Linux JNI library locally. Leave other platforms out of the JAR.
rm -r flatlaf-core/src/main/resources/com/formdev/flatlaf/natives
sed -i 's|System.getProperty( FlatSystemProperties.NATIVE_LIBRARY_PATH )|System.getProperty( FlatSystemProperties.NATIVE_LIBRARY_PATH, "%{_libdir}/flatlaf" )|' \
    flatlaf-core/src/main/java/com/formdev/flatlaf/ui/FlatNativeLibrary.java

%build
main=flatlaf-core/src/main
find "$main/java" -name '*.java' | sort > core.list
find "$main/java9" -name '*.java' | sort > desktop.list
find flatlaf-extras/src/main/java -name '*.java' | sort > extras.list
javac --release 17 -encoding UTF-8 -h include -d core @core.list
# Use the implementations for modular JDKs in place of the Java 8 fallbacks.
javac --release 17 -encoding UTF-8 -cp core -d core @desktop.list
jar --create --file flatlaf.jar -C core . -C "$main/resources" .
javac --release 17 -encoding UTF-8 -cp "core:$(xmvn-resolve com.github.weisj:jsvg)" \
    -d extras @extras.list
jar --create --file flatlaf-extras.jar -C extras . -C flatlaf-extras/src/main/resources .

home=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")
src=flatlaf-natives/flatlaf-natives-linux/src/main
%{__cxx} %{build_cxxflags} -fPIC -shared -Iinclude -I"$src/headers" \
    -I"$home/include" -I"$home/include/linux" $(pkg-config --cflags gtk+-3.0 x11) \
    "$src"/cpp/*.cpp %{build_ldflags} -L"$home/lib" -ljawt -ldl \
    $(pkg-config --libs gtk+-3.0 x11) -o flatlaf.so

%install
%mvn_artifact %{SOURCE1} flatlaf.jar
%mvn_artifact %{SOURCE2} flatlaf-extras.jar
%mvn_install
arch=%{_arch}
[ "$arch" != aarch64 ] || arch=arm64
install -Dpm 0755 flatlaf.so "%{buildroot}%{_libdir}/flatlaf/libflatlaf-linux-$arch.so"

%files -f .mfiles
%doc CHANGELOG.md README.md
%license LICENSE

%files native
%{_libdir}/flatlaf/

%changelog
%autochangelog
