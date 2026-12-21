# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           graal-sdk
Version:        25.6.5.1
Release:        %autorelease
Summary:        GraalVM SDK for Java applications
License:        UPL-1.0
URL:            https://www.graalvm.org/
VCS:            git:https://github.com/oracle/graal.git
#!RemoteAsset:  sha256:22d39298d55c6b8c21970f5768343e93747734261fab474571cb854db7528146
Source0:        https://codeload.github.com/oracle/graal/tar.gz/refs/tags/vm-%{version}#/graal-vm-%{version}.tar.gz
# mx publishes a separate dependency POM for each SDK distribution.
#!RemoteAsset:  sha256:e6e07b19c5e3dd8e60352529bd5e2966ef7d6e7dbc914522bb0233e351602e7e
Source1:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/graal-sdk/%{version}/graal-sdk-%{version}.pom
#!RemoteAsset:  sha256:de95ccad698e66ca3aaeb29f24c68e61e319ddf5f2f192431a8a817b03384e42
Source2:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/word/%{version}/word-%{version}.pom
#!RemoteAsset:  sha256:eb3d3d1a36e9b1c4eaec79f424f44c8c7970f54f78de68d6ec1a866f270209fe
Source3:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/nativeimage/%{version}/nativeimage-%{version}.pom
#!RemoteAsset:  sha256:3ba41483ae123ba34c66a75e24e12242545bed8bd8606a917ca2115836ab0237
Source4:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/collections/%{version}/collections-%{version}.pom
#!RemoteAsset:  sha256:e44c0148cdc6996742e278d4c55b922fbf9b5445e9eda1a084eaeae2c150052a
Source5:        https://maven.aliyun.com/repository/central/org/graalvm/polyglot/polyglot/%{version}/polyglot-%{version}.pom
# Java module declarations from sdk/mx.sdk/suite.py and its service files.
Source6:        graal-sdk-module-info.java
Source7:        word-module-info.java
Source8:        nativeimage-module-info.java
Source9:        collections-module-info.java
Source10:       polyglot-module-info.java
#!RemoteAsset:  sha256:5a0aa0f8686bfae17b6a5e58925b9be30ff4a2be9a4e21d17dc1abbd9f0b0db2
Source11:        https://maven.aliyun.com/repository/central/org/graalvm/truffle/truffle-dsl-processor/%{version}/truffle-dsl-processor-%{version}.pom
#!RemoteAsset:  sha256:59feb6bbaf12f6b9a13d606da1791081217b52dcbe13ef4d2a6cb9b716d1a108
Source12:        https://maven.aliyun.com/repository/central/org/graalvm/truffle/truffle-api/%{version}/truffle-api-%{version}.pom
#!RemoteAsset:  sha256:9042e06fba953005079e5251c93ca5d373d88adb284127e7a32e6c0088461476
Source13:        https://maven.aliyun.com/repository/central/org/graalvm/regex/regex/%{version}/regex-%{version}.pom
#!RemoteAsset:  sha256:011a3a5617c81d6ec5f3b8154e99ebfac24bc48e9a2fae4284a97ed4aef4a802
Source14:       https://maven.aliyun.com/repository/central/org/graalvm/sdk/jniutils/%{version}/jniutils-%{version}.pom
#!RemoteAsset:  sha256:1eea4c8e150b267de4bc1bb991382edc32188ed9048dea8093a7fc2e495f2045
Source15:       https://maven.aliyun.com/repository/central/org/graalvm/sdk/nativebridge/%{version}/nativebridge-%{version}.pom
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
The GraalVM SDK supplies Java APIs for Native Image features, machine
words, collections and polyglot applications. This package contains the
SDK libraries used to compile and run Java applications on OpenJDK.

%package truffle
Summary:        GraalVM Truffle language framework and regular expression engine

%description truffle
The Truffle API and DSL annotation processor support language
implementations on the Java virtual machine. The TRegex component
provides the regular expression engine used by GraalJS.

%prep
%autosetup -n graal-vm-%{version}
# Assemble the same five distributions that mx defines in sdk/mx.sdk.
cat > pom.xml <<'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.graalvm.sdk</groupId>
  <artifactId>sdk-build</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>collections</module>
    <module>word</module>
    <module>nativeimage</module>
    <module>polyglot</module>
    <module>graal-sdk</module>
  </modules>
</project>
EOF
for module in collections word nativeimage polyglot graal-sdk; do
    mkdir -p $module/src/main/{java,resources}
    cp %{_sourcedir}/$module-%{version}.pom $module/pom.xml
    cp %{_sourcedir}/$module-module-info.java $module/src/main/java/module-info.java
    case $module in
        graal-sdk) sources=org.graalvm.sdk ;;
        nativeimage) sources="org.graalvm.nativeimage com.oracle.svm.core.annotate" ;;
        polyglot) sources="org.graalvm.polyglot org.graalvm.home org.graalvm.options" ;;
        *) sources=org.graalvm.$module ;;
    esac
    for project in $sources; do
        cp -a sdk/src/$project/src/. $module/src/main/java/
        if [ -d $module/src/main/java/META-INF ]; then
            cp -a $module/src/main/java/META-INF $module/src/main/resources/
            rm -r $module/src/main/java/META-INF
        fi
    done
done
mkdir -p polyglot/src/main/resources/META-INF/graalvm/org.graalvm.polyglot
echo %{version} > polyglot/src/main/resources/META-INF/graalvm/org.graalvm.polyglot/version
%mvn_package :sdk-build __noinstall

# Use the system JNI library in place of the architecture-specific
# resources that mx embeds in truffle-api. Keep the explicit override.
sed -i 's|System.getProperty("truffle.attach.library")|System.getProperty("truffle.attach.library", "%{_libdir}/%{name}/libtruffleattach.so")|' \
    truffle/src/com.oracle.truffle.polyglot/src/com/oracle/truffle/polyglot/JDKSupport.java

# Link Truffle and TRegex to the distribution libraries instead of the
# relocated copies shipped by mx.
mkdir truffle-api truffle-processor truffle-regex
cp -p %{SOURCE11} truffle-processor/pom.xml
cp -p %{SOURCE12} truffle-api/pom.xml
cp -p %{SOURCE13} truffle-regex/pom.xml
%pom_add_dep org.antlr:antlr4-runtime truffle-processor
%pom_add_dep org.ow2.asm:asm truffle-api
%pom_add_dep org.ow2.asm:asm-commons truffle-api
%pom_add_dep org.jruby.jcodings:jcodings truffle-api
%pom_change_dep org.graalvm.shadowed:icu4j com.ibm.icu:icu4j:any truffle-regex
%mvn_package org.graalvm.sdk:jniutils truffle
%mvn_package org.graalvm.sdk:nativebridge truffle
%mvn_package org.graalvm.truffle: truffle
%mvn_package org.graalvm.regex: truffle

%build -p
%set_build_flags
%{__cc} $CFLAGS -fPIC -shared -D_GNU_SOURCE \
    -I%{java_home}/include -I%{java_home}/include/linux \
    truffle/src/com.oracle.truffle.attach/src/truffle_attach.c \
    $LDFLAGS -ldl -pthread -o libtruffleattach.so
bridge=sdk/src/org.graalvm.nativebridge.processor/src
find "$bridge" -name '*.java' | sort > processor-sources
javac -d processors @processor-sources
cp -a "$bridge/META-INF" processors/

%build -a
# Compile the API against the SDK produced by the reactor above.
classpath=$(build-classpath objectweb-asm/asm objectweb-asm/asm-commons \
    jcodings/jcodings antlr4/antlr4-runtime icu4j/icu4j)
for module in collections word nativeimage polyglot; do
    classpath="$classpath:$module/target/classes"
done
for module in jniutils nativebridge; do
    src=sdk/src/org.graalvm.$module/src
    find "$src" -name '*.java' | sort > "$module.src"
    javac --release 17 -cp "$classpath" -processorpath processors \
        -d "$module/classes" @"$module.src"
    if [ -d "$src/META-INF" ]; then
        cp -a "$src/META-INF" "$module/classes/"
    fi
    jar --create --file "$module.jar" -C "$module/classes" .
    classpath="$classpath:$module/classes"
done
%mvn_artifact %{SOURCE14} jniutils.jar
%mvn_artifact %{SOURCE15} nativebridge.jar

processor=truffle-processor/classes
api=truffle-api/classes
mkdir "$processor" "$api" truffle-regex/classes
find truffle/src/com.oracle.truffle.dsl.processor/src -name '*.java' | sort > processor.src
javac -cp "$classpath" -d "$processor" @processor.src
cp -a truffle/src/com.oracle.truffle.dsl.processor/src/META-INF "$processor/"

# The base project is compiled without annotation processing, as in mx.
find truffle/src/com.oracle.truffle.api/src -name '*.java' | sort > core.src
javac --release 17 -cp "$classpath" -d "$api" @core.src
cp -a truffle/src/com.oracle.truffle.api/src/META-INF "$api"
for project in api.{exception,dsl,profiles,debug,utilities,strings,staticobject,instrumentation,interop,library,object,bytecode} \
        object polyglot host sandbox; do
    src=truffle/src/com.oracle.truffle.$project/src
    find "$src" -name '*.java' | sort >> api.src
    if [ -d "$src/META-INF" ]; then
        cp -a "$src/META-INF" "$api/"
    fi
done
xargs sed -i -e 's/com\.oracle\.truffle\.api\.impl\.asm\./org.objectweb.asm./g' \
    -e 's/org\.graalvm\.shadowed\.org\.jcodings\./org.jcodings./g' < api.src
# Truffle uses these JDK APIs to establish module access at startup.
javac --add-exports java.base/jdk.internal.access=ALL-UNNAMED \
    --add-exports java.base/jdk.internal.module=ALL-UNNAMED \
    --add-exports java.base/jdk.internal.misc=ALL-UNNAMED \
    -cp "$api:$classpath" -processorpath "$processor:processors:$classpath" \
    -d "$api" @api.src
for feature in 9 21; do
    find "truffle/src/com.oracle.truffle.api.jdk$feature/src" -name '*.java' > override.src
    javac --release "$feature" -cp "$api:$classpath" \
        -d "$api/META-INF/versions/$feature" @override.src
done
echo 'Multi-Release: true' > truffle.mf
mkdir -p "$api/META-INF/graalvm/org.graalvm.truffle"
echo %{version} > "$api/META-INF/graalvm/org.graalvm.truffle/version"
# Include the virtual-thread implementation in the multi-release JAR.
javac --release 21 -d truffle-api/java21 \
    truffle/src/com.oracle.truffle.api.jdk21/src/com/oracle/truffle/api/impl/JDKAccessor.java
jar --create --manifest truffle.mf --file truffle-api.jar -C "$api" . --release 21 -C truffle-api/java21 .
jar --create --file truffle-processor.jar -C "$processor" .

src=regex/src/com.oracle.truffle.regex/src
find "$src" -name '*.java' | sort > regex.src
xargs sed -i 's/org\.graalvm\.shadowed\.com\.ibm\.icu\./com.ibm.icu./g' < regex.src
javac --release 17 -cp "$api:$classpath" -processorpath "$processor:$classpath" \
    -d truffle-regex/classes @regex.src
cp -a "$src/META-INF" truffle-regex/classes/
jar --create --file truffle-regex.jar -C truffle-regex/classes .
%mvn_artifact truffle-processor/pom.xml truffle-processor.jar
%mvn_artifact truffle-api/pom.xml truffle-api.jar
%mvn_artifact truffle-regex/pom.xml truffle-regex.jar

%install -a
install -Dpm0755 libtruffleattach.so %{buildroot}%{_libdir}/%{name}/libtruffleattach.so

%files -f .mfiles
%doc sdk/README.md
%license sdk/LICENSE.md

%files truffle -f .mfiles-truffle
%doc truffle/README.md
%license truffle/LICENSE.md
%{_libdir}/%{name}/

%changelog
%autochangelog
