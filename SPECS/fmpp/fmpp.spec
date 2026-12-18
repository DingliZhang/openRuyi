# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fmpp
Version:        0.9.16
Release:        %autorelease
Summary:        Text file preprocessor based on Apache FreeMarker
License:        Apache-2.0
URL:            https://github.com/freemarker/fmpp
VCS:            git:https://github.com/freemarker/fmpp.git
#!RemoteAsset:  sha256:6a0fd412246d97405a19a37f035926a7e3d7cf28fa0dbb702d26685d11c6c64c
Source0:        https://codeload.github.com/freemarker/fmpp/tar.gz/refs/tags/v%{version}#/fmpp-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Read image dimensions using JDK ImageIO.
Patch0:         2000-read-image-dimensions-with-imageio.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.beanshell:bsh)
BuildRequires:  mvn(org.freemarker:freemarker)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
FMPP processes file trees using FreeMarker templates. It loads structured
data for code generation, documentation and other text processing tasks.

%prep
%autosetup -N
rm -r lib
sed -i 's/[[:space:]]*$//' src/main/java/fmpp/dataloaders/HtmlUtilsDataLoader.java
%patch -P0 -p1

# Extract the POM published by the upstream Ant build.
sed -n '/^<project xmlns=/,/^<\/project>/p' build.xml > pom.xml
sed -i 's/${mavenVersion}/%{version}/g; s/${dependency\.[^}]*}/any/g' pom.xml
%pom_remove_dep :imageinfo
%pom_add_dep org.apache.ant:ant::provided
stamp=$(date -u -r build.xml +%%Y-%%m-%%dT%%H:%%M:%%SZ)
sed -i "s/@TIMESTAMP@/$stamp/" src/main/resources/fmpp/version.properties

%install -a
%jpackage_script -h fmpp.tools.CommandLine '' '' fmpp/fmpp:freemarker/freemarker:beanshell/bsh:xml-commons-resolver/xml-resolver fmpp true

%files -f .mfiles
%doc README.txt
%license LICENSE.txt
%{_bindir}/fmpp

%changelog
%autochangelog
