# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reflectasm
Version:        1.11.9
Release:        %autorelease
Summary:        Java reflection using bytecode generation
License:        BSD-3-Clause
URL:            https://github.com/EsotericSoftware/reflectasm
VCS:            git:https://github.com/EsotericSoftware/reflectasm.git
#!RemoteAsset:  sha256:fb82b31e10c7173b6481b7aa5387deaa3591cfd55b7dee361b2de79211ae3b1a
Source0:        https://codeload.github.com/EsotericSoftware/reflectasm/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The upstream package-private constructor tests use ClassLoader.defineClass.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -DargLine=--add-opens=java.base/java.lang=ALL-UNNAMED

BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(junit:junit)

%description
ReflectASM uses ASM to generate bytecode for accessing Java fields,
methods and constructors.

%prep
%autosetup -n %{name}-%{name}-%{version}
rm -f build/*.jar lib/*.jar
# Upstream e3a88f636 generates Java 6 class files for compressed stack frames.
sed -i "s/cw.visit(V1_1,/cw.visit(V1_6,/" src/com/esotericsoftware/reflectasm/*Access.java
%pom_remove_plugin :maven-compiler-plugin
# Use the system ASM library in both the Maven and OSGi metadata.
%pom_remove_plugin :maven-shade-plugin
%pom_xpath_set '//pom:Import-Package' '*'
%pom_xpath_inject '//pom:instructions' '<Automatic-Module-Name>com.esotericsoftware.reflectasm</Automatic-Module-Name>'

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
