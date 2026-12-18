# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           streambuffer
Version:        1.5.10
Release:        %autorelease
Summary:        Streaming XML buffers for Java
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/metro-xmlstreambuffer
VCS:            git:https://github.com/eclipse-ee4j/metro-xmlstreambuffer.git
#!RemoteAsset:  sha256:d16cb8620cdaeb0a697c788129db5eabff80fa2140947c0a512760b17cf2bd1e
Source0:        https://codeload.github.com/eclipse-ee4j/metro-xmlstreambuffer/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:javax.activation)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex)

%description
XML Stream Buffer records XML events and supports replay through StAX
and SAX readers. Metro uses it to process XML messages incrementally.

%prep
%autosetup -n metro-xmlstreambuffer-%{version}
mv streambuffer/{pom.xml,src} .
# The Java EE API is packaged under its javax namespace.
%pom_change_dep com.sun.activation:jakarta.activation com.sun.activation:javax.activation:any
%pom_xpath_remove pom:build
rm src/main/java/module-info.java

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
