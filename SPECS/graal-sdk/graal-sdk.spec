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
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
The GraalVM SDK supplies Java APIs for Native Image features, machine
words, collections and polyglot applications. This package contains the
SDK libraries used to compile and run Java applications on OpenJDK.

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

%build -p
find sdk/src/org.graalvm.{nativebridge,polyglot}.processor/src -name '*.java' > processor-sources
javac --release 17 -d processors @processor-sources

%files -f .mfiles
%doc sdk/README.md
%license sdk/LICENSE.md

%changelog
%autochangelog
