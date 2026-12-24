# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kryo-4
Version:        4.0.3
Release:        %autorelease
Summary:        Kryo 4 serialization library with embedded ReflectASM
License:        BSD-3-Clause
URL:            https://github.com/EsotericSoftware/kryo
VCS:            git:https://github.com/EsotericSoftware/kryo.git
#!RemoteAsset:  sha256:b082fae724a449d3a2f26acf6c4cde529809fcae438a97e0d06949473934e281
Source0:        https://codeload.github.com/EsotericSoftware/kryo/tar.gz/refs/tags/kryo-parent-%{version}#/kryo-kryo-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the JDK 9+ cleaner and support the 64-bit buffer size on recent JDKs.
Patch2000:      2000-use-current-direct-buffer-apis.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(com.esotericsoftware:minlog)
BuildRequires:  mvn(com.esotericsoftware:reflectasm)
BuildRequires:  mvn(org.objenesis:objenesis)

%description
Kryo 4 provides the object pool and I/O APIs used by Spark and Chill.
The kryo-shaded artifact embeds ReflectASM and relocates its ASM dependency.

%prep
%autosetup -N -n kryo-kryo-parent-%{version}
find . -type f -name '*.jar' -delete
sed -i 's/\r$//' src/com/esotericsoftware/kryo/util/UnsafeUtil.java
%autopatch -p1

%pom_disable_module pom-main.xml
%pom_remove_plugin :maven-enforcer-plugin
%pom_xpath_set '//pom:source[text()="1.7"]' 8
%pom_xpath_set '//pom:target[text()="1.7"]' 8
%pom_xpath_remove '//pom:dependency[pom:classifier="shaded"]'

# ReflectASM uses the system ASM. Relocate it only in the compatibility JAR.
# Bnd already embeds ReflectASM before shading. Keep its ASM dependency private.
%pom_xpath_set '//pom:Import-Package' '
  !org.objectweb.asm*,!com.esotericsoftware.reflectasm*,!com.esotericsoftware.kryo*,
  sun.reflect;resolution:=optional,sun.misc;resolution:=optional,sun.nio.ch;resolution:=optional,*' pom-shaded.xml
%pom_xpath_remove '//pom:dependency/pom:classifier|//pom:dependency/pom:exclusions' pom-shaded.xml
%pom_xpath_set '//pom:artifactSet/pom:includes/pom:include' com.esotericsoftware:reflectasm pom-shaded.xml
%pom_xpath_inject '//pom:artifactSet/pom:includes' '<include>org.ow2.asm:asm</include>' pom-shaded.xml
%pom_xpath_inject '//pom:plugin[pom:artifactId="maven-shade-plugin"]/pom:configuration' '
  <filters>
    <filter><artifact>com.esotericsoftware:reflectasm</artifact><excludes><exclude>**</exclude></excludes></filter>
    <filter><artifact>org.ow2.asm:asm</artifact><excludes><exclude>META-INF/MANIFEST.MF</exclude></excludes></filter>
  </filters>
  <relocations><relocation>
    <pattern>org.objectweb.asm</pattern>
    <shadedPattern>com.esotericsoftware.asm</shadedPattern>
  </relocation></relocations>' pom-shaded.xml
%pom_xpath_set '//pom:minimizeJar' false pom-shaded.xml
%mvn_compat_version com.esotericsoftware:kryo-parent:pom:%{version} 4 %{version}

# The shaded library embeds ReflectASM and ASM.
cp %{_licensedir}/objectweb-asm/LICENSE.txt LICENSE-asm
cp %{_licensedir}/reflectasm/license.txt LICENSE-reflectasm

%files -f .mfiles
%doc README.md
%license license.txt LICENSE-*

%changelog
%autochangelog
