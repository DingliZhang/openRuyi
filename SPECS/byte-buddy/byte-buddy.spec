# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           byte-buddy
Version:        1.18.12
Release:        %autorelease
Summary:        Java library for creating and modifying classes at runtime
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://bytebuddy.net/
VCS:            git:https://github.com/raphw/byte-buddy.git
#!RemoteAsset:  sha256:d942cde4fb0ef51622b542f92b280d0c2029931582122a1d6bc7821890669265
Source0:        https://codeload.github.com/raphw/byte-buddy/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
Source1:        byte-buddy.mf
Source2:        byte-buddy-agent.mf
Source3:        byte-buddy-dep.mf
Source4:        BuildTransformations.java
Source5:        build-transformations.xml
BuildArch:      noarch
BuildSystem:    maven

# The full upstream test reactor depends on Mockito, which consumes Byte Buddy.
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dmaven.test.skip=true

BuildRequires:  maven-local
BuildRequires:  mvn(codes.rafael.asmjdkbridge:asm-jdk-bridge:0.0.13)
BuildRequires:  mvn(codes.rafael.modulemaker:modulemaker-maven-plugin)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:jna-platform)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.ow2.asm:asm:9.10.1)
BuildRequires:  mvn(org.ow2.asm:asm-commons:9.10.1)
BuildRequires:  unzip

%description
Byte Buddy provides APIs for generating and modifying Java class files.

%package dep
Summary:        Byte Buddy library with external ASM dependencies
License:        Apache-2.0

%description dep
The Byte Buddy library with its ASM APIs in their original packages.

%package agent
Summary:        Java instrumentation agent for Byte Buddy
License:        Apache-2.0

%description agent
The Byte Buddy agent provides Java instrumentation access and attach
support on OpenRuyi.

%prep
%autosetup -n byte-buddy-byte-buddy-%{version}

# Keep the three release library modules and their published parent.
%pom_disable_module byte-buddy-benchmark
%pom_disable_module byte-buddy-android
%pom_disable_module byte-buddy-android-test
%pom_disable_module byte-buddy-maven-plugin
%pom_disable_module byte-buddy-gradle-plugin
%pom_xpath_set pom:project/pom:version %{version}
%pom_xpath_remove pom:project/pom:build
%pom_xpath_remove pom:project/pom:profiles
for module in byte-buddy byte-buddy-dep byte-buddy-agent; do
    %pom_xpath_set pom:project/pom:parent/pom:version %{version} "$module"
done
%pom_remove_plugin :pitest-maven byte-buddy
%pom_remove_plugin :spotbugs-maven-plugin byte-buddy
%pom_remove_plugin :maven-bundle-plugin byte-buddy
%pom_remove_plugin :maven-bundle-plugin byte-buddy-agent
%pom_xpath_remove 'pom:project/pom:dependencies/pom:dependency[pom:scope="test"]' byte-buddy-dep
%pom_xpath_remove 'pom:project/pom:dependencies/pom:dependency[pom:scope="test"]' byte-buddy-agent
%pom_xpath_remove pom:project/pom:profiles byte-buddy-dep
%pom_xpath_remove pom:project/pom:profiles byte-buddy-agent

# Use the just-compiled Byte Buddy to apply all of the upstream release
# transformations instead of loading a previous Byte Buddy build.
%pom_remove_plugin :byte-buddy-maven-plugin byte-buddy-dep
install -Dpm 0644 %{SOURCE4} byte-buddy-dep/release-tools/org/openruyi/bytebuddy/BuildTransformations.java
%pom_add_plugin :maven-antrun-plugin:3.1.0 byte-buddy-dep "$(cat %{SOURCE5})"

# Use the released OSGi and Java agent manifest headers.
cp -p %{SOURCE1} byte-buddy/bundle.mf
cp -p %{SOURCE2} byte-buddy-agent/bundle.mf
cp -p %{SOURCE3} byte-buddy-dep/bundle.mf
%pom_remove_plugin :maven-jar-plugin byte-buddy
%pom_remove_plugin :maven-jar-plugin byte-buddy-agent
for module in byte-buddy byte-buddy-dep byte-buddy-agent; do
    %pom_add_plugin :maven-jar-plugin "$module" '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
done
# Build the Java agent for Linux without the prebuilt Windows JNI libraries.
%pom_xpath_inject "pom:project/pom:build/pom:resources/pom:resource[pom:directory='src/main/resources']" \
    '<excludes><exclude>win32-*/**</exclude></excludes>' byte-buddy-agent

%mvn_package :byte-buddy-dep dep
%mvn_package :byte-buddy-agent agent

%build -a
# Register the shaded JAR against the reduced POM produced by Shade.
rm -f .xmvn-reactor
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact -DrequiresJava=8 byte-buddy/dependency-reduced-pom.xml byte-buddy/target/byte-buddy-%{version}.jar
%mvn_artifact -DrequiresJava=8 byte-buddy-dep/pom.xml byte-buddy-dep/target/byte-buddy-dep-%{version}.jar
%mvn_artifact -DrequiresJava=8 byte-buddy-agent/pom.xml byte-buddy-agent/target/byte-buddy-agent-%{version}.jar

%check
jar tf byte-buddy/target/byte-buddy-%{version}.jar > byte-buddy/target/jar-contents
grep -Fx net/bytebuddy/ByteBuddy.class byte-buddy/target/jar-contents
grep -Fx net/bytebuddy/jar/asm/ClassReader.class byte-buddy/target/jar-contents
grep -Fx META-INF/licenses/ASM byte-buddy/target/jar-contents
grep -Fx META-INF/versions/24/net/bytebuddy/jar/asmjdkbridge/JdkClassReader.class byte-buddy/target/jar-contents
grep -Fx META-INF/versions/9/module-info.class byte-buddy/target/jar-contents
javap -classpath byte-buddy/target/byte-buddy-%{version}.jar net.bytebuddy.ByteBuddy | grep -F 'public boolean equals(java.lang.Object)'
jar tf byte-buddy-agent/target/byte-buddy-agent-%{version}.jar > byte-buddy-agent/target/jar-contents
grep -Fx net/bytebuddy/agent/ByteBuddyAgent.class byte-buddy-agent/target/jar-contents
grep -Fx META-INF/versions/9/module-info.class byte-buddy-agent/target/jar-contents
unzip -p byte-buddy-agent/target/byte-buddy-agent-%{version}.jar META-INF/MANIFEST.MF \
    | tr -d '\r' | grep -Fx 'Premain-Class: net.bytebuddy.agent.Installer'

%files -f .mfiles
%doc README.md release-notes.md
%license LICENSE NOTICE

%files dep -f .mfiles-dep
%license LICENSE NOTICE

%files agent -f .mfiles-agent
%license LICENSE NOTICE

%changelog
%autochangelog
