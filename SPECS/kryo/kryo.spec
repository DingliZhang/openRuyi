# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global compat 4.0.3

Name:           kryo
Version:        5.7.1
Release:        %autorelease
Summary:        Java object graph serialization framework
License:        BSD-3-Clause AND Apache-2.0
URL:            https://github.com/EsotericSoftware/kryo
VCS:            git:https://github.com/EsotericSoftware/kryo.git
#!RemoteAsset:  sha256:9fa4f1673e42a2c4a6651290326387af8f97957ff35305108c314fc8e0c4a222
Source0:        https://codeload.github.com/EsotericSoftware/kryo/tar.gz/refs/tags/%{name}-parent-%{version}#/%{name}-%{name}-parent-%{version}.tar.gz
#!RemoteAsset:  sha256:b082fae724a449d3a2f26acf6c4cde529809fcae438a97e0d06949473934e281
Source1:        https://codeload.github.com/EsotericSoftware/kryo/tar.gz/refs/tags/%{name}-parent-%{compat}#/%{name}-%{name}-parent-%{compat}.tar.gz
# Use the JDK 9+ cleaner and support the 64-bit buffer size on recent JDKs.
Patch2000:      2000-use-current-direct-buffer-apis.patch
BuildArch:      noarch
BuildSystem:    maven
# Only the optional Kotlin interoperability test uses the Kotlin toolchain.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -DskipKotlin

BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(com.esotericsoftware:minlog)
BuildRequires:  mvn(com.esotericsoftware:reflectasm)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Kryo serializes and copies Java objects. The upstream reactor also builds
a relocated library for applications using the kryo5 Java namespace.
The 4.x compatibility library retains the pool API required by Spark.

%prep
%autosetup -N -a 1 -n %{name}-%{name}-parent-%{version}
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

# Spark and Hive's Iceberg handler need the original pool and I/O APIs.
mv kryo-kryo-parent-%{compat} compat
%pom_xpath_inject '/pom:project/pom:modules' '<module>compat</module>'
%pom_disable_module pom-main.xml compat
%pom_remove_plugin :maven-enforcer-plugin compat
%pom_xpath_set '//pom:source[text()="1.7"]' 8 compat
%pom_xpath_set '//pom:target[text()="1.7"]' 8 compat
%pom_xpath_remove '//pom:dependency[pom:classifier="shaded"]' compat

# Run the upstream tests in the shaded module since it is the only 4.x output.
%pom_remove_plugin :maven-surefire-plugin compat/pom-shaded.xml
%pom_add_plugin :maven-surefire-plugin compat/pom-shaded.xml '
  <configuration><argLine>
    --add-opens java.base/java.lang=ALL-UNNAMED
    --add-opens java.base/java.util=ALL-UNNAMED
    --add-opens java.base/java.nio=ALL-UNNAMED
    --add-opens java.base/java.util.concurrent.atomic=ALL-UNNAMED
    --add-opens java.base/java.lang.invoke=ALL-UNNAMED
    --add-opens java.base/sun.nio.ch=ALL-UNNAMED
    --add-opens java.base/sun.util.calendar=ALL-UNNAMED
    --add-opens java.base/java.net=ALL-UNNAMED
    --add-opens java.base/java.math=ALL-UNNAMED
    --add-opens java.base/java.nio.charset=ALL-UNNAMED
    --add-opens java.base/java.time=ALL-UNNAMED
    --add-opens java.base/java.io=ALL-UNNAMED
  </argLine></configuration>'

# ReflectASM uses the system ASM. Relocate it only in the compatibility JAR.
# Bnd already embeds ReflectASM before shading. Keep its ASM dependency private.
%pom_xpath_set '//pom:Import-Package' '
  !org.objectweb.asm*,!com.esotericsoftware.reflectasm*,!com.esotericsoftware.kryo*,
  sun.reflect;resolution:=optional,sun.misc;resolution:=optional,sun.nio.ch;resolution:=optional,*' compat/pom-shaded.xml
%pom_xpath_remove '//pom:dependency/pom:classifier|//pom:dependency/pom:exclusions' compat/pom-shaded.xml
%pom_xpath_set '//pom:artifactSet/pom:includes/pom:include' com.esotericsoftware:reflectasm compat/pom-shaded.xml
%pom_xpath_inject '//pom:artifactSet/pom:includes' '<include>org.ow2.asm:asm</include>' compat/pom-shaded.xml
%pom_xpath_inject '//pom:plugin[pom:artifactId="maven-shade-plugin"]/pom:configuration' '
  <filters>
    <filter><artifact>com.esotericsoftware:reflectasm</artifact><excludes><exclude>**</exclude></excludes></filter>
    <filter><artifact>org.ow2.asm:asm</artifact><excludes><exclude>META-INF/MANIFEST.MF</exclude></excludes></filter>
  </filters>
  <relocations><relocation>
    <pattern>org.objectweb.asm</pattern>
    <shadedPattern>com.esotericsoftware.asm</shadedPattern>
  </relocation></relocations>' compat/pom-shaded.xml
%pom_xpath_set '//pom:minimizeJar' false compat/pom-shaded.xml
%mvn_compat_version com.esotericsoftware:kryo-parent:pom:%{compat} 4 %{compat}
%mvn_compat_version com.esotericsoftware:kryo-parent:pom:%{version} "" %{version}

sed -i 's/\r$//' compat/src/com/esotericsoftware/kryo/util/UnsafeUtil.java
%autopatch -p1

# On modern JDKs the feature number comes first and a top-level sublist
# references the backing list through root. Keep both sets of wire fixtures.
sed -i 's/Integer.parseInt(System.getProperty("java.version").*;/Runtime.version().feature();/' \
    compat/test/com/esotericsoftware/kryo/SerializationCompatTest.java
sed -i 's/getDeclaredField("parent")/getDeclaredField("root")/' \
    compat/test/com/esotericsoftware/kryo/ReferenceTest.java

# Preserve the notices for the dependencies relocated by the two shaded JARs.
cp %{_licensedir}/objectweb-asm/LICENSE.txt LICENSE-asm
cp %{_licensedir}/objenesis/LICENSE.txt LICENSE-objenesis
cp %{_licensedir}/reflectasm/license.txt LICENSE-reflectasm
cp %{_licensedir}/minlog/license.txt LICENSE-minlog

%files -f .mfiles
%doc README.md
%license LICENSE.md compat/license.txt LICENSE-*

%changelog
%autochangelog
