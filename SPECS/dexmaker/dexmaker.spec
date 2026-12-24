# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dexmaker
Version:        1.5
Release:        %autorelease
Summary:        Dalvik bytecode generator and proxy API for Java
License:        Apache-2.0
URL:            https://github.com/linkedin/dexmaker
VCS:            git:https://github.com/linkedin/dexmaker.git
# Last upstream revision including both the monitorExit fix and the dx source tree.
%global commit  5a8a842d5a9ce29a98ff38ddff87287c2ec60277
#!RemoteAsset:  sha256:c34e84ae099c60519520a26e632041ab21f69d7efbbb5d0d77a64040457449e7
Source0:        https://codeload.github.com/linkedin/dexmaker/tar.gz/%{commit}#/dexmaker-%{commit}.tar.gz
# The DroidParts release relocates the two namespaces for Android applications.
#!RemoteAsset:  sha256:b7d90b82385f60c04b46446a655a19b16f00fec2516ab0c83833dc993f1b0f30
Source1:        https://maven.aliyun.com/repository/central/org/droidparts/dexmaker/dexmaker/%{version}/dexmaker-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local

%description
Dexmaker generates DEX bytecode through a Java API and can load generated
classes and proxies when running on Android.

%prep
%autosetup -n dexmaker-%{commit}
cp -p %{SOURCE1} pom.xml
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE

# Keep Android's dx implementation private to the relocated DexMaker API.
dest=src/main/java/org/droidparts/dexmaker
install -d "$dest"
cp -a dexmaker/src/main/java/com/android/dx/. "$dest"
find "$dest" -name '*.java' -exec sed -E -i \
    -e 's/com\.android\.dx\.(cf|dex|io|rop|ssa|util|Version)\b/org.droidparts.dexmaker.dx.\1/g' \
    -e 's/com\.android\.dx\b/org.droidparts.dexmaker/g' {} +
cp -a dx/src/main/java/com/android/dx "$dest/"
find "$dest/dx" -name '*.java' -exec sed -i 's/com\.android\.dx/org.droidparts.dexmaker.dx/g' {} +

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
