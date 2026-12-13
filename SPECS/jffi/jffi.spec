# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The only ELF object is a resource inside the native JAR.
%global debug_package %{nil}

Name:           jffi
Version:        1.3.13
Release:        %autorelease
Summary:        Java Foreign Function Interface
License:        Apache-2.0 OR LGPL-3.0-or-later
URL:            https://github.com/jnr/jffi
VCS:            git:https://github.com/jnr/jffi.git
#!RemoteAsset:  sha256:299a1656b7ca35593623160f5bca988ea773c49480eb33d495256f46ccfc655d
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
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

Requires:       libffi%{?_isa}

%description
JFFI invokes native functions and implements native callbacks from Java.
The Java archives include the native classifier for this system architecture.

%prep
%autosetup -n jffi-jffi-%{version}
rm -rf archive lib

# Use the locally built JNI library in place of the archived binaries.
%pom_remove_plugin :maven-antrun-plugin
%pom_xpath_remove pom:properties/pom:maven.test.skip
%pom_xpath_remove pom:properties/pom:maven.test.failure.ignore
%pom_xpath_inject pom:build '
  <testResources>
    <testResource>
      <directory>${project.build.directory}</directory>
      <includes><include>jni/**/*.so</include></includes>
    </testResource>
  </testResources>'

# Reuse the OSGi host manifest for the plain JAR paired with the fragment.
%pom_xpath_inject '//pom:execution[pom:id="default-jar"]/pom:configuration/pom:archive' '
    <manifestFile>${project.build.directory}/META-INF-complete/MANIFEST.MF</manifestFile>'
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
