# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           google-gson
Version:        2.13.2
Release:        %autorelease
Summary:        Conversion between Java objects and JSON
License:        Apache-2.0
URL:            https://github.com/google/gson
VCS:            git:https://github.com/google/gson.git
#!RemoteAsset:  sha256:cd766ae605d73e1a2f057fd4469f0b8bc0aa112140d11a817f599f68beefb168
Source0:        https://codeload.github.com/google/gson/tar.gz/refs/tags/gson-parent-%{version}#/gson-gson-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.guava:guava-testlib)
BuildRequires:  mvn(com.google.truth:truth)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
Gson reads and writes JSON using Java objects. It supports generic types,
custom adapters and streaming parsers.

%package extras
Summary:        Additional type adapters and utilities for Gson

%description extras
Gson Extras contains type adapters for polymorphic types, graph structures
and other specialized uses of Gson.

%prep
%autosetup -n gson-gson-parent-%{version}
# The auxiliary projects exercise external tools or other runtimes.
# The proto adapter depends on Protobuf, whose utilities depend on Gson.
%pom_disable_module metrics
%pom_disable_module proto
%pom_disable_module test-jpms
%pom_disable_module test-graal-native-image
%pom_disable_module test-shrinker

# Keep the Java 8 library target and JDK 17 tests without the Error Prone
# compiler or the formatting and publication steps.
%pom_remove_plugin :maven-compiler-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :spotless-maven-plugin
%pom_remove_plugin :maven-artifact-plugin
%pom_remove_plugin -r :central-publishing-maven-plugin
%pom_remove_plugin -r :maven-failsafe-plugin
%pom_change_dep javax.annotation:jsr250-api javax.annotation:javax.annotation-api extras
%pom_remove_plugin :templating-maven-plugin gson
sed 's/${project.version}/%{version}/g' gson/src/main/java-templates/com/google/gson/internal/GsonBuildConfig.java \
    > gson/src/main/java/com/google/gson/internal/GsonBuildConfig.java
%pom_remove_plugin :moditect-maven-plugin gson

# EnumWithObfuscatedTest requires ProGuard to rewrite its compiled fixture.
%pom_remove_plugin :copy-rename-maven-plugin gson
%pom_remove_plugin :proguard-maven-plugin gson
%pom_xpath_remove 'pom:execution[pom:id="post-obfuscate-class"]' gson
%pom_xpath_inject pom:testExcludes '<exclude>**/EnumWithObfuscatedTest.java</exclude>' gson

%build -p
%mvn_package :gson-extras extras

%build -a
# Compile the upstream Java 9 descriptor separately from the Java 8 classes.
javac --release 9 --module-version %{version} \
    --module-path "$(xmvn-resolve com.google.errorprone:error_prone_annotations)" \
    --patch-module com.google.gson=gson/target/classes \
    -d module-classes gson/src/main/java/module-info.java
jar --update --file gson/target/gson-%{version}.jar --release 9 -C module-classes module-info.class

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE

%files extras -f .mfiles-extras
%license LICENSE

%changelog
%autochangelog
