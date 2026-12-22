# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           cglib
Version:        3.3.0
Release:        %autorelease
Summary:        Bytecode generation for Java classes
License:        Apache-2.0
URL:            https://github.com/cglib/cglib
VCS:            git:https://github.com/cglib/cglib.git
#!RemoteAsset:  sha256:0c16a5d9d94e96690df19ec649a17b39eecfdb87504dcfc05a44bf5e910a6d1f
Source0:        https://codeload.github.com/cglib/cglib/tar.gz/refs/tags/RELEASE_3_3_0#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the distribution build toolchain and allow the upstream test VM to define generated classes.
Patch2000:      2000-build-and-test-cglib-offline.patch
# Exercise CGLIB reflection and proxies on current Java.
Patch2001:      2001-test-proxies-with-the-current-jdk.patch

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :cglib
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
CGLIB generates Java bytecode for proxy objects, method interception, bean
properties, and adapters. This package provides the standard CGLIB library.

%prep
%autosetup -N -n cglib-RELEASE_3_3_0
sed -i 's/\r$//' pom.xml cglib/pom.xml cglib/src/test/java/net/sf/cglib/{proxy/TestEnhancer,reflect/TestFastClass}.java
sed -i "/^        <plugins>$/,/^        <\/plugins>$/d" pom.xml
%autopatch -p1
install -Dpm 0644 LICENSE cglib/src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE cglib/src/main/resources/META-INF/NOTICE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
