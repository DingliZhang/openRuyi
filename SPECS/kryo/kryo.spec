# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kryo
Version:        5.7.1
Release:        %autorelease
Summary:        Java object graph serialization framework
License:        BSD-3-Clause AND Apache-2.0
URL:            https://github.com/EsotericSoftware/kryo
VCS:            git:https://github.com/EsotericSoftware/kryo.git
#!RemoteAsset:  sha256:9fa4f1673e42a2c4a6651290326387af8f97957ff35305108c314fc8e0c4a222
Source0:        https://codeload.github.com/EsotericSoftware/kryo/tar.gz/refs/tags/%{name}-parent-%{version}#/%{name}-%{name}-parent-%{version}.tar.gz
BuildArch:      noarch
# Only the optional Kotlin interoperability test uses the Kotlin toolchain.
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipKotlin

BuildRequires:  maven-local
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(com.esotericsoftware:minlog)
BuildRequires:  mvn(com.esotericsoftware:reflectasm)
BuildRequires:  mvn(org.objenesis:objenesis)

%description
Kryo serializes and copies Java objects. The upstream reactor also builds
a relocated library for applications using the kryo5 Java namespace.

%prep
%autosetup -n %{name}-%{name}-parent-%{version}
find . -type f -name '*.jar' -delete
%pom_disable_module benchmarks
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-assembly-plugin main
%pom_remove_plugin :clirr-maven-plugin main
# Both modules compile the same sources. Only shade the dependencies
# that are not already present in the versioned module.
%pom_xpath_inject '//pom:filters' '
  <filter><artifact>com.esotericsoftware:kryo</artifact><excludes><exclude>**</exclude></excludes></filter>
  <filter><artifact>org.ow2.asm:asm</artifact><excludes><exclude>META-INF/MANIFEST.MF</exclude></excludes></filter>' main-versioned
%pom_xpath_set '//pom:createSourcesJar' false main-versioned
%pom_xpath_set '//pom:shadeSourcesContent' false main-versioned
%pom_xpath_set '//pom:pattern[text()="com.esotericsoftware.asm"]' org.objectweb.asm main-versioned
%pom_xpath_inject '//pom:instructions' '<Automatic-Module-Name>com.esotericsoftware.kryo</Automatic-Module-Name>' main
%mvn_compat_version com.esotericsoftware:kryo-parent:pom:%{version} "" %{version}

# Preserve the notices for libraries relocated into the kryo5 JAR.
cp %{_licensedir}/objectweb-asm/LICENSE.txt LICENSE-asm
cp %{_licensedir}/objenesis/LICENSE.txt LICENSE-objenesis
cp %{_licensedir}/reflectasm/license.txt LICENSE-reflectasm
cp %{_licensedir}/minlog/license.txt LICENSE-minlog

%files -f .mfiles
%doc README.md
%license LICENSE.md LICENSE-*

%changelog
%autochangelog
