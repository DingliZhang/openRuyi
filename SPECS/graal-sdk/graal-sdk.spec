# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           graal-sdk
Version:        23.1.2
Release:        %autorelease
Summary:        GraalVM SDK for Java applications
License:        UPL-1.0
URL:            https://www.graalvm.org/
VCS:            git:https://github.com/oracle/graal.git
#!RemoteAsset:  sha256:6793d79e9ae0a576f830adb2bc0a5abb20916798705384036b00287a084860de
Source0:        https://codeload.github.com/oracle/graal/tar.gz/refs/tags/vm-%{version}#/graal-vm-%{version}.tar.gz
# mx publishes a separate dependency POM for each SDK distribution.
#!RemoteAsset:  sha256:fb2d719811daa98151222ab90d7741b556f45b912040091e8ab6207967b65597
Source1:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/graal-sdk/%{version}/graal-sdk-%{version}.pom
#!RemoteAsset:  sha256:f61ef1332b966614de225899647989920ff5f48ce54330f1473bc64bf73d7c30
Source2:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/word/%{version}/word-%{version}.pom
#!RemoteAsset:  sha256:57acd50a4dd641b550096b99d71dbea218e863037cf11b5ae1d9e7c1a997806d
Source3:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/nativeimage/%{version}/nativeimage-%{version}.pom
#!RemoteAsset:  sha256:c344b003c8c6f1ece627bfcc4ff88aba0a681c4d12505d28bb85435d53c89c32
Source4:        https://maven.aliyun.com/repository/central/org/graalvm/sdk/collections/%{version}/collections-%{version}.pom
#!RemoteAsset:  sha256:dd2317a92764c32c66ffcbbdfe40beb5edcd771f2e3620670b99a723c798199c
Source5:        https://maven.aliyun.com/repository/central/org/graalvm/polyglot/polyglot/%{version}/polyglot-%{version}.pom
# Java module declarations from sdk/mx.sdk/suite.py and its service files.
Source6:        graal-sdk-module-info.java
Source7:        word-module-info.java
Source8:        nativeimage-module-info.java
Source9:        collections-module-info.java
Source10:       polyglot-module-info.java
#!RemoteAsset:  sha256:0034589921d32437259abf56d78f25e146ac8e8dbb6fe6d2bf621282cb701217
Source11:        https://maven.aliyun.com/repository/central/org/graalvm/truffle/truffle-dsl-processor/%{version}/truffle-dsl-processor-%{version}.pom
#!RemoteAsset:  sha256:c769aa57963f2684256dedb5e5e83119e10d5a26bd9b3159bbd42f69a5d9d1ed
Source12:        https://maven.aliyun.com/repository/central/org/graalvm/truffle/truffle-api/%{version}/truffle-api-%{version}.pom
#!RemoteAsset:  sha256:2ef7c4493d5c2009b632dd59b41aa4115fb2a401002d7a35ae3b510cb6748919
Source13:        https://maven.aliyun.com/repository/central/org/graalvm/regex/regex/%{version}/regex-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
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
        if [ -d sdk/src/$project.test/src ]; then
            mkdir -p $module/src/test/java
            cp -a sdk/src/$project.test/src/. $module/src/test/java/
            %pom_add_dep junit:junit::test $module
            # Select JUnit 4 explicitly for the system JUnit dependency.
            %pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin $module '
                <dependencies>
                  <dependency>
                    <groupId>org.apache.maven.surefire</groupId>
                    <artifactId>surefire-junit4</artifactId>
                    <version>SYSTEM</version>
                  </dependency>
                </dependencies>'
        fi
    done
done
mkdir -p polyglot/src/main/resources/META-INF/graalvm/org.graalvm.polyglot
echo %{version} > polyglot/src/main/resources/META-INF/graalvm/org.graalvm.polyglot/version
# The upstream processor generates both directions of the Polyglot
# bridge between the class path and the module path.
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:any polyglot '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>org.graalvm.polyglot.processor.PolyglotProcessor</annotationProcessor>
    </annotationProcessors>
    <compilerArgs>
      <arg>-processorpath</arg>
      <arg>${project.basedir}/../processors</arg>
    </compilerArgs>
  </configuration>'
%mvn_package :sdk-build __noinstall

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
%mvn_package org.graalvm.truffle: truffle
%mvn_package org.graalvm.regex: truffle

%build -p
find sdk/src/org.graalvm.{nativebridge,polyglot}.processor/src -name '*.java' > processor-sources
javac --release 17 -d processors @processor-sources

%build -a
# Compile the API against the SDK produced by the reactor above.
classpath=$(build-classpath objectweb-asm/asm objectweb-asm/asm-commons \
    jcodings/jcodings antlr4/antlr4-runtime icu4j/icu4j)
for module in collections word nativeimage polyglot; do
    classpath="$classpath:$module/target/classes"
done
processor=truffle-processor/classes
api=truffle-api/classes
mkdir "$processor" "$api" truffle-regex/classes
find truffle/src/com.oracle.truffle.dsl.processor/src -name '*.java' | sort > processor.src
javac --release 17 -cp "$classpath" -d "$processor" @processor.src
cp -a truffle/src/com.oracle.truffle.dsl.processor/src/META-INF "$processor/"

# The base project is compiled without annotation processing, as in mx.
find truffle/src/com.oracle.truffle.api/src -name '*.java' | sort > core.src
javac --release 17 -cp "$classpath" -d "$api" @core.src
cp -a truffle/src/com.oracle.truffle.api/src/META-INF "$api"
for project in api.{exception,dsl,profiles,debug,utilities,strings,staticobject,instrumentation,interop,library,object} \
        object polyglot host; do
    src=truffle/src/com.oracle.truffle.$project/src
    find "$src" -name '*.java' | sort >> api.src
    if [ -d "$src/META-INF" ]; then
        cp -a "$src/META-INF" "$api/"
    fi
done
xargs sed -i -e 's/com\.oracle\.truffle\.api\.impl\.asm\./org.objectweb.asm./g' \
    -e 's/org\.graalvm\.shadowed\.org\.jcodings\./org.jcodings./g' < api.src
javac --release 17 -cp "$api:$classpath" -processorpath "$processor:$classpath" -d "$api" @api.src
mkdir -p "$api/META-INF/graalvm/org.graalvm.truffle"
echo %{version} > "$api/META-INF/graalvm/org.graalvm.truffle/version"
# Include the virtual-thread implementation in the multi-release JAR.
javac --release 21 -d truffle-api/java21 \
    truffle/src/com.oracle.truffle.api.jdk21/src/com/oracle/truffle/api/impl/JDKAccessor.java
jar --create --file truffle-api.jar -C "$api" . --release 21 -C truffle-api/java21 .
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

%files -f .mfiles
%doc sdk/README.md
%license sdk/LICENSE.md

%files truffle -f .mfiles-truffle
%doc truffle/README.md
%license truffle/LICENSE.md

%changelog
%autochangelog
