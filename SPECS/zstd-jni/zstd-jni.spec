# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global upstream_version 1.5.7-6
Name:           zstd-jni
Version:        1.5.7.6
Release:        %autorelease
Summary:        JNI bindings for Zstandard compression
License:        BSD-2-Clause
URL:            https://github.com/luben/zstd-jni
VCS:            git:https://github.com/luben/zstd-jni.git
#!RemoteAsset:  sha256:ff3a5989d1e0f0b51aa3087e276080be97679d0ace64c6f9c195116a5fcd6d28
Source0:        https://codeload.github.com/luben/zstd-jni/tar.gz/refs/tags/v%{upstream_version}
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  make
%description
Java bindings and native Linux x86_64 library for Zstandard compression.
%prep
%autosetup -n zstd-jni-%{upstream_version}
cat > src/main/java/com/github/luben/zstd/util/ZstdVersion.java <<'JAVA'
package com.github.luben.zstd.util;
public final class ZstdVersion {
    public static final String VERSION = "1.5.7-6";
    private ZstdVersion() {
    }
}
JAVA
echo 'include_directories("/usr/lib64/jvm/java-25-openjdk/include" "/usr/lib64/jvm/java-25-openjdk/include/linux")' >> CMakeLists.txt
cat > zstd-jni.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.github.luben</groupId><artifactId>zstd-jni</artifactId><version>1.5.7-6</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes target/native-build
export JAVA_HOME=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")
(cd target/native-build && cmake ../../ && make %{?_smp_mflags})
find src/main/java -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/java-sources
javac --release 11 -encoding UTF-8 -d target/classes @target/java-sources
install -d target/classes/linux/amd64
cp -p target/native-build/libzstd-jni-%{upstream_version}.so target/classes/linux/amd64/
jar --create --file target/zstd-jni.jar -C target/classes .
%mvn_artifact zstd-jni.pom target/zstd-jni.jar
%install
%mvn_install
%check
jar tf target/zstd-jni.jar | grep -Fx 'linux/amd64/libzstd-jni-1.5.7-6.so'
jar tf target/zstd-jni.jar | grep -Fx 'com/github/luben/zstd/Zstd.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
