# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global bitshuffle_version 0.3.4
%global debug_package %{nil}
%global native_resource org/xerial/snappy/native/Linux/%{_target_cpu}/libsnappyjava.so
%ifarch x86_64
%global native_processors x86-64;processor=x64;processor=amd64
%else
%global native_processors %{_target_cpu}
%endif

Name:           snappy-java
Version:        1.1.10.12
Release:        %autorelease
Summary:        JNI bindings for Snappy compression
License:        Apache-2.0 AND MIT
URL:            https://github.com/xerial/snappy-java
VCS:            git:https://github.com/xerial/snappy-java.git
#!RemoteAsset:  sha256:0cb4da2f18335d535294d98768dc7043e6e9e8632594e85b0cc8332268d67190
Source0:        https://codeload.github.com/xerial/snappy-java/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:a7de2e8f79201ac427a360d9583dd5c1c07a6d000d5f131f4ba7e61afab70774
Source1:        https://maven.aliyun.com/repository/central/org/xerial/snappy/snappy-java/%{version}/snappy-java-%{version}.pom
#!RemoteAsset:  sha256:275a5f329b9eba2e4e7a540e8a4211f01a919a59f2b428299da680c7f0a15c3e
Source2:        https://codeload.github.com/kiyo-masui/bitshuffle/tar.gz/refs/tags/%{bitshuffle_version}#/bitshuffle-%{bitshuffle_version}.tar.gz

BuildSystem:    maven
# Adapt the published POM and preserve the Java module name and OSGi metadata.
# Downstream for https://github.com/xerial/snappy-java/blob/v1.1.10.12/build.sbt
Patch2000:      2000-build-release-jar-with-maven.patch
# Use system Snappy and compile the original BitShuffle sources offline.
# Downstream for https://github.com/xerial/snappy-java/blob/v1.1.10.12/Makefile
Patch2001:      2001-build-jni-with-system-snappy.patch
# Preserve the compression-ratio bound while allowing newer Snappy encoders.
# Downstream for https://github.com/xerial/snappy-java/issues/100
Patch2002:      2002-accept-better-compression-in-write-batching-test.patch

BuildOption(build):  -j

BuildRequires:  binutils
BuildRequires:  gcc-c++
BuildRequires:  java-25-openjdk-devel
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.osgi:org.osgi.core) = 6.0.0
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(snappy) >= 1.2.2
BuildRequires:  tar

# RPM cannot inspect the ELF library inside the JAR for dependencies.
Requires:       glibc%{?_isa}
Requires:       snappy%{?_isa} >= 1.2.2
Provides:       bundled(bitshuffle) = %{bitshuffle_version}

%description
Java bindings for Snappy compression with native Snappy and BitShuffle support.

%prep
# The release POM is published separately by sbt.
%autosetup -N
cp -p %{SOURCE1} pom.xml
%autopatch -p1
sed -i -e 's/@NATIVE_ARCH@/%{_target_cpu}/' -e 's/@NATIVE_PROCESSORS@/%{native_processors}/' pom.xml
# Remove the archives' prebuilt native libraries and architecture probe.
find src/main/resources/org/xerial/snappy/native -type f ! -name README -delete
find src/test/resources/lib -type f -delete
rm -f lib/org/xerial/snappy/OSInfo.class
snappy_version=$(pkg-config --modversion snappy)
sed -i "s/^SNAPPY_VERSION=.*/SNAPPY_VERSION=$snappy_version/" src/main/resources/org/xerial/snappy/VERSION

%build -p
export JAVA_HOME=%{java_home}
%make_build native USE_SYSTEM_SNAPPY=1 OS_NAME=Linux OS_ARCH=%{_target_cpu} \
    LIB_FOLDER=Linux/%{_target_cpu} snappy-jar-version=%{name}-%{version} \
    BITSHUFFLE_ARCHIVE=%{SOURCE2} RPM_LD_FLAGS="%{build_ldflags}"
cp -p target/bitshuffle-%{bitshuffle_version}/LICENSE LICENSE-BitShuffle

%check
jarfile=target/%{name}-%{version}.jar
jar tf "$jarfile" | grep -Fx '%{native_resource}'
jar --describe-module --file "$jarfile" | grep -F 'org.xerial.snappy@%{version} automatic'
readelf -d src/main/resources/%{native_resource} | grep -F '[libsnappy.so.1]'
javac --module-path "$jarfile" --add-modules org.xerial.snappy -d target/check \
    src/test/resources/integration/SnappyIntegrationTest.java
java --module-path "$jarfile" --add-modules org.xerial.snappy --enable-native-access=org.xerial.snappy \
    -cp target/check SnappyIntegrationTest

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE-BitShuffle NOTICE

%changelog
%autochangelog
