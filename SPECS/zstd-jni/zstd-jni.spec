# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global upstream_version 1.5.7-6
%ifarch x86_64
%global zstd_java_arch amd64
%else
%global zstd_java_arch %{_target_cpu}
%endif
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
Java bindings and native Linux library for Zstandard compression.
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
install -d target/classes/linux/%{zstd_java_arch}
cp -p target/native-build/libzstd-jni-%{upstream_version}.so target/classes/linux/%{zstd_java_arch}/
jar --create --file target/zstd-jni.jar -C target/classes .
%mvn_artifact zstd-jni.pom target/zstd-jni.jar
%install
%mvn_install
%check
jar tf target/zstd-jni.jar | grep -Fx 'linux/%{zstd_java_arch}/libzstd-jni-1.5.7-6.so'
jar tf target/zstd-jni.jar | grep -Fx 'com/github/luben/zstd/Zstd.class'
cat > TestZstd.java <<'JAVA'
import com.github.luben.zstd.Zstd;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

public class TestZstd {
    public static void main(String[] args) throws Exception {
        byte[] input = "openruyi-zstd-jni-check".getBytes(StandardCharsets.UTF_8);
        byte[] compressedBuffer = new byte[input.length + 512];
        long compressedSize = Zstd.compress(compressedBuffer, input, 3);
        byte[] compressed = Arrays.copyOf(compressedBuffer, (int) compressedSize);
        byte[] output = new byte[input.length];
        long outputSize = Zstd.decompress(output, compressed);
        if (outputSize != input.length || !Arrays.equals(input, output)) {
            throw new IllegalStateException("zstd round trip failed");
        }
    }
}
JAVA
javac -cp target/zstd-jni.jar TestZstd.java
java -cp target/zstd-jni.jar:. TestZstd
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
