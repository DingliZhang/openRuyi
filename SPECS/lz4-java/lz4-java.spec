# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global lz4_commit aa4647fad575d01a874aaaadcdbe8e6a40e072f5
%ifarch x86_64
%global jvm_arch amd64
%else
%global jvm_arch %{_arch}
%endif

# RandomizedTesting and Jazzer provide additional test harnesses.
%bcond extended_tests 0

Name:           lz4-java
Version:        1.14.1
Release:        %autorelease
Summary:        LZ4 compression and XXHash hashing for Java
License:        Apache-2.0 AND BSD-2-Clause
URL:            https://github.com/yawkat/lz4-java
VCS:            git:https://github.com/yawkat/lz4-java.git
#!RemoteAsset:  sha256:2b6142434b9f9dc24535d661cdf71f773d1a96fd4bbf04bca73347ed44f920c3
Source0:        https://codeload.github.com/yawkat/lz4-java/tar.gz/refs/tags/v%{version}#/lz4-java-%{version}.tar.gz
#!RemoteAsset:  sha256:0a88fadf4a4c74e533e311dd6d46bd1fe379f4064482e8c980899bc1b0e48403
Source1:        https://maven.aliyun.com/repository/central/at/yawk/lz4/lz4-java/%{version}/lz4-java-%{version}-sources.jar
#!RemoteAsset:  sha256:d3690dcdd05d0f6762e1494379f323cad6bc161e1fd0bff16ee3592cb4bd1ecb
Source2:        https://codeload.github.com/lz4/lz4/tar.gz/%{lz4_commit}#/lz4-%{lz4_commit}.tar.gz
Source3:        lz4-java.mf
BuildSystem:    maven

BuildOption(build):  -j -- -Darch.id=%{jvm_arch}

BuildRequires:  binutils
BuildRequires:  gcc
BuildRequires:  java-17-openjdk-devel
BuildRequires:  lz4
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-commons)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  tar
BuildRequires:  unzip
%if %{with extended_tests}
BuildRequires:  mvn(com.carrotsearch.randomizedtesting:randomizedtesting-runner)
BuildRequires:  mvn(com.code-intelligence:jazzer-junit)
%endif

%description
Java implementations and JNI bindings for LZ4 compression and XXHash
hashing. The JAR includes safe Java, Unsafe, and native implementations,
as well as block and frame streams.

%prep
%autosetup -n lz4-java-%{version}

# Use the exact C library commit recorded in the upstream release tag.
tar -xf %{SOURCE2} -C src/lz4 --strip-components=1 lz4-%{lz4_commit}/lib
cp -p src/lz4/lib/LICENSE LICENSE-lz4.txt

# Use the 16 generated Java sources from the matching Maven release sources.
# All handwritten Java and JNI sources come from the release tag.
install -d generated-release
unzip -q %{SOURCE1} \
    net/jpountz/lz4/LZ4HCJavaSafeCompressor.java \
    net/jpountz/lz4/LZ4HCJavaUnsafeCompressor.java \
    net/jpountz/lz4/LZ4JavaSafeCompressor.java \
    net/jpountz/lz4/LZ4JavaSafeFastDecompressor.java \
    net/jpountz/lz4/LZ4JavaSafeSafeDecompressor.java \
    net/jpountz/lz4/LZ4JavaUnsafeCompressor.java \
    net/jpountz/lz4/LZ4JavaUnsafeFastDecompressor.java \
    net/jpountz/lz4/LZ4JavaUnsafeSafeDecompressor.java \
    net/jpountz/xxhash/StreamingXXHash32JavaSafe.java \
    net/jpountz/xxhash/StreamingXXHash32JavaUnsafe.java \
    net/jpountz/xxhash/StreamingXXHash64JavaSafe.java \
    net/jpountz/xxhash/StreamingXXHash64JavaUnsafe.java \
    net/jpountz/xxhash/XXHash32JavaSafe.java \
    net/jpountz/xxhash/XXHash32JavaUnsafe.java \
    net/jpountz/xxhash/XXHash64JavaSafe.java \
    net/jpountz/xxhash/XXHash64JavaUnsafe.java \
    -d generated-release

find .mvn -maxdepth 1 -name extensions.xml -delete
%pom_xpath_set pom:project/pom:version %{version}
%pom_xpath_set pom:project/pom:properties/pom:generated.sources.dir generated-release
%pom_xpath_set pom:project/pom:properties/pom:native.ldflags '${env.RPM_LD_FLAGS}'

# Keep the upstream Linux antrun profile for native compilation.
antrun="pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-antrun-plugin']"
%pom_xpath_remove "$antrun/pom:dependencies"
%pom_xpath_remove "$antrun/pom:executions"
%pom_remove_plugin :bnd-maven-plugin
%pom_remove_plugin :gradle-module-metadata-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

# Preserve Java 7 bytecode and use the default JDK for tests and JNI.
compiler="//pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:executions/pom:execution"
%pom_xpath_remove "$compiler[pom:id='default-compile']/pom:configuration/pom:jdkToolchain"
%pom_xpath_inject "$compiler[pom:id='default-compile']/pom:configuration" \
    '<executable>%{_libdir}/jvm/java-17-openjdk/bin/javac</executable>'

cp -p %{SOURCE3} bundle.mf
%pom_xpath_set "//pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive/pom:manifestFile" bundle.mf
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 LICENSE-lz4.txt src/main/resources/META-INF/LICENSE-lz4.txt

%if %{without extended_tests}
%pom_remove_dep com.carrotsearch.randomizedtesting:randomizedtesting-runner
%pom_remove_dep com.code-intelligence:jazzer-junit
%pom_xpath_set "pom:project/pom:dependencies/pom:dependency[starts-with(pom:groupId,'org.junit.')]/pom:version" 5.9.3
%pom_xpath_set "pom:project/pom:dependencies/pom:dependency[pom:groupId='org.junit.platform']/pom:version" 1.9.3
%pom_xpath_inject "$compiler[pom:id='default-testCompile']/pom:configuration" '
<testExcludes>
    <testExclude>**/fuzz/**</testExclude>
    <testExclude>**/AbstractLZ4Test.java</testExclude>
    <testExclude>**/LZ4BlockStreamingTest.java</testExclude>
    <testExclude>**/LZ4Test.java</testExclude>
    <testExclude>**/XXHash32Test.java</testExclude>
    <testExclude>**/XXHash64Test.java</testExclude>
</testExcludes>'
%endif

# The release declares the original org.lz4 group as a compatibility capability.
%mvn_alias :lz4-java org.lz4:lz4-java

%check
artifact=target/lz4-java-%{version}.jar
native=net/jpountz/util/linux/%{jvm_arch}/liblz4-java.so
jar tf "$artifact" > target/jar-contents
grep -Fx "$native" target/jar-contents
grep -Fx net/jpountz/lz4/LZ4JavaUnsafeSafeDecompressor.class target/jar-contents
grep -Fx net/jpountz/xxhash/StreamingXXHash64JavaSafe.class target/jar-contents
unzip -p "$artifact" "$native" > target/liblz4-java.so
readelf -h target/liblz4-java.so
test -s target/surefire-reports/TEST-net.jpountz.lz4.LZ4FactoryTest.xml
test -s target/surefire-reports/TEST-net.jpountz.lz4.LZ4FrameIOStreamTest.xml

%files -f .mfiles
%doc README.md CHANGES.md
%license LICENSE.txt LICENSE-lz4.txt

%changelog
%autochangelog
