# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global common_version 1.2.2
%global service_version 1.1.1
%global javapoet_version 1.13.0
%global compile_testing_version 0.24.0

Name:           auto
Version:        1.11.0
Release:        %autorelease
Summary:        Java code generation utilities
License:        Apache-2.0
URL:            https://github.com/google/auto
VCS:            git:https://github.com/google/auto.git
#!RemoteAsset:  sha256:d285d0638f62f8b87012bd2f608e8f06fd0133b24673a58c13a4b7ec393743d3
Source0:        https://codeload.github.com/google/auto/tar.gz/refs/tags/auto-value-%{version}#/auto-auto-value-%{version}.tar.gz
# Auto modules have separate release tags.
#!RemoteAsset:  sha256:d90a05fdb1a5f39582ad7cb314823a6cdd9fde55d302ec67e91cd30c3e8583bf
Source1:        https://codeload.github.com/google/auto/tar.gz/refs/tags/auto-common-%{common_version}#/auto-auto-common-%{common_version}.tar.gz
#!RemoteAsset:  sha256:1abb39aa84aeef1832e62cfb79b8ae28f2182b6e825a0043e6d5b19ea2b3538d
Source2:        https://codeload.github.com/google/auto/tar.gz/refs/tags/auto-service-%{service_version}#/auto-auto-service-%{service_version}.tar.gz
#!RemoteAsset:  sha256:86af0c8907734645197f25028ac07983b40b4948a58ea2b29e3376e66b85f8e2
Source3:        https://codeload.github.com/square/javapoet/tar.gz/refs/tags/javapoet-%{javapoet_version}#/javapoet-javapoet-%{javapoet_version}.tar.gz
#!RemoteAsset:  sha256:64b50e14665b1d3891b15c509d1c763c88d000d09819989bcfcff2a44cce221f
Source4:        https://codeload.github.com/google/escapevelocity/tar.gz/refs/tags/escapevelocity-1.1#/escapevelocity-escapevelocity-1.1.tar.gz
#!RemoteAsset:  sha256:9ba1133790e8cea4586cded2434b21ae10f680a74d3f0437c6bdb23ceaea70fe
Source5:        https://codeload.github.com/tbroyer/gradle-incap-helper/tar.gz/refs/tags/v1.0.0#/gradle-incap-helper-v1.0.0.tar.gz
# The compiler test library and Auto Common need each other during testing.
#!RemoteAsset:  sha256:d0a0f3ed6d8cdbb8c014533ace4422102ed0f96231b3a6319035df63388ee4c5
Source6:        https://codeload.github.com/google/compile-testing/tar.gz/refs/tags/v%{compile_testing_version}#/compile-testing-v%{compile_testing_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.jimfs:jimfs)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.eclipse.jdt:ecj)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Google Auto provides Java utilities for compile-time code generation.

%package value-annotations
Summary:        Annotations for AutoValue classes and builders

%description value-annotations
The AutoValue annotations describe immutable value classes, builders and
extensions. The annotations can be used without the annotation processor.

%package value
Summary:        Annotation processors for immutable Java types

%description value
AutoValue generates immutable value objects, builders and implementations
of Java annotations at compile time.

%global value_version %{version}

%package common
Version:        %{common_version}
Summary:        Utilities for writing Java annotation processors

%description common
Auto Common provides utilities for inspecting Java types and elements
in annotation processors.

%package service-annotations
Version:        %{service_version}
Summary:        Annotation for Java service providers

%description service-annotations
The AutoService annotation identifies implementations of Java services.

%package service
Version:        %{service_version}
Summary:        Annotation processor for Java service registrations

%description service
AutoService generates META-INF/services provider files for ServiceLoader.

%package -n javapoet
Version:        %{javapoet_version}
Summary:        Java API for generating Java source files
URL:            https://github.com/square/javapoet

%description -n javapoet
JavaPoet generates source files from models of Java types and methods.

%package -n compile-testing
Version:        %{compile_testing_version}
Summary:        Assertions for Java compiler and annotation processor tests
URL:            https://github.com/google/compile-testing

%description -n compile-testing
Compile Testing runs the Java compiler and provides assertions for
diagnostics, generated files and syntax trees.

%prep
%setup -q -n auto-auto-value-%{value_version} -a 1 -a 2 -a 3 -a 4 -a 5 -a 6
mv auto-auto-common-*/common auto-common
mv auto-auto-service-*/service auto-service
mv gradle-incap-helper-* incap
mv javapoet-javapoet-* javapoet
mv escapevelocity-escapevelocity-* escapevelocity
mv compile-testing-%{compile_testing_version} compile-testing

# Use the release sources for Common and Service in the upstream reactor.
mv build-pom.xml pom.xml
%pom_xpath_replace pom:modules '
  <modules>
    <module>value</module>
    <module>javapoet</module>
    <module>auto-common</module>
    <module>compile-testing</module>
    <module>javapoet-tests</module>
    <module>auto-common-tests</module>
    <module>auto-service</module>
  </modules>'

%pom_xpath_inject /pom:project/pom:parent '<relativePath/>' javapoet auto-common auto-service
%pom_remove_plugin :maven-checkstyle-plugin javapoet
%pom_xpath_remove pom:compilerId javapoet
%pom_xpath_remove 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:dependencies' javapoet
%pom_change_dep org.eclipse.jdt.core.compiler:ecj org.eclipse.jdt:ecj javapoet
%pom_add_dep org.checkerframework:checker-qual auto-common
%pom_remove_plugin :central-publishing-maven-plugin compile-testing
%pom_remove_plugin :maven-javadoc-plugin compile-testing
%pom_remove_plugin :maven-source-plugin compile-testing
%pom_xpath_remove pom:prerequisites compile-testing
%pom_xpath_remove pom:annotationProcessorPaths compile-testing
%pom_xpath_set pom:autovalue.version %{value_version} compile-testing
%pom_add_dep com.google.auto.value:auto-value:%{value_version}:provided compile-testing
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration' '
  <annotationProcessors>
    <annotationProcessor>com.google.auto.value.processor.AutoValueProcessor</annotationProcessor>
  </annotationProcessors>' compile-testing

# Compile Testing uses Auto Common, which uses JavaPoet. Run their original
# tests in separate reactor modules after Compile Testing has been built.
for lib in javapoet auto-common; do
    mkdir -p "$lib-tests/src"
    cp "$lib/pom.xml" "$lib-tests/"
    mv "$lib/src/test" "$lib-tests/src/"
    %pom_xpath_set /pom:project/pom:artifactId "$lib-tests" "$lib-tests"
    %pom_remove_dep :compile-testing "$lib"
    %mvn_package ":$lib-tests" __noinstall
done
%pom_xpath_set 'pom:dependency[pom:artifactId="compile-testing"]/pom:version' %{compile_testing_version} \
    javapoet-tests auto-common-tests auto-service
%pom_xpath_set 'pom:dependency[pom:artifactId="auto-common"]/pom:version' %{common_version} auto-service/processor
%pom_add_dep 'com.squareup:javapoet:${project.version}:test' javapoet-tests
%pom_add_dep 'com.google.auto:auto-common:${project.version}:test' auto-common-tests


# javac reads the declared parameter name from the local variable table.
sed -i 's/"java.lang.String arg0"/"java.lang.String bar"/' \
    javapoet-tests/src/test/java/com/squareup/javapoet/ParameterSpecTest.java
# Mockito copies javac symbols to check that ClassName never invokes getKind().
%pom_add_plugin :maven-surefire-plugin javapoet-tests '
  <configuration>
    <argLine>--add-opens=jdk.compiler/com.sun.tools.javac.code=ALL-UNNAMED</argLine>
  </configuration>'

# Keep the AutoValue source and binary API at Java 8. The processor is
# built before Compile Testing, which itself needs the processor.
%pom_xpath_inject /pom:project/pom:properties '<maven.compiler.release>8</maven.compiler.release>' value
# These integration builds use the Gradle and GWT toolchains.
%pom_disable_module src/it/functional value
%pom_disable_module src/it/gwtserializer value
%pom_remove_plugin :maven-invoker-plugin value/annotations value/processor
%pom_xpath_remove pom:testSourceDirectory value/processor
%pom_xpath_remove 'pom:dependency[pom:scope="test"]' value/processor
%pom_xpath_remove pom:annotationProcessorPaths value/processor

# Compile the upstream private libraries from source and let Maven Shade
# apply the release's relocation rules.
for dep in auto-common auto-service-annotations javapoet escapevelocity incap; do
    %pom_remove_dep ":$dep" value/processor
done
%pom_add_dep org.jspecify:jspecify value/processor
for dir in auto-common auto-service/annotations javapoet escapevelocity incap/lib; do
    cp -a "$dir/src/main/java/." value/src/main/java/
done
find value/src/main/java/com/google/auto/common -name '*.java' -exec sed -i \
    's/org.checkerframework.checker.nullness.qual.Nullable/org.jspecify.annotations.Nullable/g' {} +
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:includes' '
    <include>com/google/auto/common/**/*.java</include>
    <include>com/google/auto/service/**/*.java</include>
    <include>com/google/escapevelocity/**/*.java</include>
    <include>com/squareup/javapoet/**/*.java</include>
    <include>net/ltgt/gradle/incap/**/*.java</include>' value/processor

%build -p
# Generate processor registrations and incremental compilation metadata.
mkdir -p generators
cp=$(xmvn-resolve -c com.google.guava:guava org.checkerframework:checker-qual org.jspecify:jspecify)
find auto-common/src/main/java auto-service/{annotations,processor}/src/main/java \
    javapoet/src/main/java incap/{lib,processor}/src/main/java -name '*.java' | sort > generators.list
javac --release 8 -encoding UTF-8 -proc:none -cp "$cp" -d generators @generators.list
export AUTO_PROCESSOR_PATH="$PWD/generators:$cp"
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:compilerArgs' '
    <arg>-processorpath</arg><arg>${env.AUTO_PROCESSOR_PATH}</arg>
    <arg>-processor</arg><arg>com.google.auto.service.processor.AutoServiceProcessor,net.ltgt.gradle.incap.processor.IncrementalAnnotationProcessorProcessor</arg>' value/processor
%mvn_package :build-only __noinstall
%mvn_package :auto-common common
%mvn_package :auto-service-aggregator service-annotations
%mvn_package :auto-service-annotations service-annotations
%mvn_package :auto-service service
%mvn_package :javapoet javapoet
%mvn_package :compile-testing compile-testing
%mvn_package :auto-value-parent value-annotations
%mvn_package :auto-value-annotations value-annotations
%mvn_package :auto-value value

%files value-annotations -f .mfiles-value-annotations
%doc README.md
%license LICENSE

%files value -f .mfiles-value
%doc value/README.md
%license LICENSE escapevelocity/NOTICE

%files common -f .mfiles-common
%doc auto-common/README.md
%license auto-auto-common-%{common_version}/LICENSE

%files service-annotations -f .mfiles-service-annotations
%license auto-auto-service-%{service_version}/LICENSE

%files service -f .mfiles-service
%doc auto-service/README.md
%license auto-auto-service-%{service_version}/LICENSE

%files -n javapoet -f .mfiles-javapoet
%doc javapoet/README.md
%license javapoet/LICENSE.txt

%files -n compile-testing -f .mfiles-compile-testing
%doc compile-testing/README.md
%license compile-testing/LICENSE.txt

%changelog
%autochangelog
