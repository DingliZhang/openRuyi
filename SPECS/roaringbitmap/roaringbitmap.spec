# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream RoaringBitmap

Name:           roaringbitmap
Version:        1.6.31
Release:        %autorelease
Summary:        Compressed bitmaps for Java
License:        Apache-2.0
URL:            https://github.com/RoaringBitmap/RoaringBitmap
VCS:            git:https://github.com/RoaringBitmap/RoaringBitmap.git
#!RemoteAsset:  sha256:bd0945ec658e40839bc3e6201a267f37ccaa421458843fc8ba06823e172d5c99
Source0:        https://codeload.github.com/RoaringBitmap/RoaringBitmap/tar.gz/refs/tags/%{version}#/%{upstream}-%{version}.tar.gz
#!RemoteAsset:  sha256:040a14ea9ff6a7fd73ef7aa4a0b6ee9b6ea153da3223a94e816d2b8d0eafaba0
Source1:        https://maven.aliyun.com/repository/central/org/roaringbitmap/%{upstream}/%{version}/%{upstream}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local

%description
RoaringBitmap provides compressed sets of integers with efficient set
operations, serialization and memory-mapped access.

%prep
%autosetup -n %{upstream}-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
mv roaringbitmap/src .
cp %{SOURCE1} pom.xml
mv src/main/java/module-info.java .

%build -a
# Match the Java 8 library, Java 9 module descriptor and Java 11 ArraysShim.
javac --release 9 --patch-module roaringbitmap=target/classes -d target/module module-info.java
javac --release 9 -cp target/classes -d target/java11 src/java11/java/org/roaringbitmap/ArraysShim.java
jar --update --file target/%{upstream}-%{version}.jar -C target/module module-info.class \
    --release 11 -C target/java11 .

%files -f .mfiles
%doc AUTHORS README.md
%license LICENSE

%changelog
%autochangelog
