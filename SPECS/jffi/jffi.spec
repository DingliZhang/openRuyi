# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The only ELF object is a resource inside the native JAR.
%global debug_package %{nil}

Name:           jffi
Version:        1.4.7
Release:        %autorelease
Summary:        Java Foreign Function Interface
License:        Apache-2.0 OR LGPL-3.0-or-later
URL:            https://github.com/jnr/jffi
VCS:            git:https://github.com/jnr/jffi.git
#!RemoteAsset:  sha256:be9b8369acac1baa1b08872ecfd64c7d8fe00206ad65bca830881edbb3293e52
Source0:        https://codeload.github.com/jnr/jffi/tar.gz/refs/tags/jffi-%{version}#/jffi-%{version}-source.tar.gz
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  ant
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  maven-local
BuildRequires:  pkgconfig(libffi)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(com.github.jnr:jnr-parent:pom:)

Requires:       libffi%{?_isa}

%description
JFFI invokes native functions and implements native callbacks from Java.
The Java archives include the native classifier for this system architecture.

%prep
%autosetup -n jffi-jffi-%{version}
rm -rf archive lib

# Use the locally built JNI library in place of the archived binaries.
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-javadoc-plugin
# Java 9 exposes sun.misc.Unsafe from jdk.unsupported. Compile all sources
# together instead of using a separate JDK 8 toolchain for UnsafeMemoryIO.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:executions"
%pom_xpath_inject pom:properties '<maven.compiler.release>9</maven.compiler.release>'
%pom_xpath_remove pom:properties/pom:maven.test.skip
%pom_xpath_remove pom:properties/pom:maven.test.failure.ignore
%pom_xpath_inject pom:build '
  <testResources>
    <testResource>
      <directory>${project.build.directory}</directory>
      <includes><include>jni/**/*.so</include></includes>
    </testResource>
  </testResources>'

# JFFI puts the OSGi host in its complete assembly. The regular Java
# artifact also hosts the native fragment when the JARs are split.
%pom_add_plugin :maven-jar-plugin . '
    <configuration>
        <archive>
            <manifestFile>${project.build.directory}/META-INF-complete/MANIFEST.MF</manifestFile>
        </archive>
    </configuration>'
%mvn_package :jffi:jar:native: __default

%build -p
%set_build_flags
# Ant generates Version.java, JNI headers and the native library with the
# ABI version supplied by version.xml. Keep the header classes out of Maven.
ant -Duse.system.libffi=1 -Dbuild.dir=target -Dbuild.classes.dir=target/header-classes \
    -Dbuild.native.dir=target/native-build compile
install -Dpm0755 target/native-build/libjffi-*.so -t target/jni/%{_arch}-Linux
%make_build -f libtest/GNUmakefile

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
