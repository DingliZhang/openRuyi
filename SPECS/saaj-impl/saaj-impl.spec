# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           saaj-impl
Version:        1.5.3
Release:        %autorelease
Summary:        Java EE SOAP with Attachments implementation
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/metro-saaj
VCS:            git:https://github.com/eclipse-ee4j/metro-saaj.git
#!RemoteAsset:  sha256:d442cdae272c9292022c2cb8719a85ea6a2789889a572f59a90439978f59fe5b
Source0:        https://codeload.github.com/eclipse-ee4j/metro-saaj/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  saaj-ri
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(com.sun.xml.fastinfoset:FastInfoset)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.soap:jakarta.xml.soap-api)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.jvnet.mimepull:mimepull)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex)

%description
The Metro SAAJ implementation creates and processes SOAP 1.1 and 1.2
messages with MIME attachments in the javax.xml.soap namespace.

%prep
%autosetup -n metro-saaj-%{version}
# The Java 8 API uses the class path rather than a module descriptor.
rm saaj-ri/src/main/java/module-info.java
%pom_xpath_remove pom:build . saaj-ri

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
