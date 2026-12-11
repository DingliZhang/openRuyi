# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           antlr4-4.13.1
Version:        4.13.1
Release:        %autorelease
Summary:        ANTLR %{version} parser runtime and Maven parent
License:        BSD-3-Clause
URL:            https://www.antlr.org/
VCS:            git:https://github.com/antlr/antlr4.git
#!RemoteAsset:  sha256:da20d487524d7f0a8b13f73a8dc326de7fc2e5775f5a49693c0a4e59c6b1410c
Source0:        https://codeload.github.com/antlr/antlr4/tar.gz/refs/tags/%{version}#/antlr4-%{version}.tar.gz
Source1:        RuntimeXPathCheck.java
BuildArch:      noarch
BuildSystem:    maven

# The Java runtime builds before the grammars in the tool and plugin reactor.
BuildOption(build):  -j -- -pl :antlr4-runtime -am

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:9)
BuildRequires:  unzip

%description
The ANTLR Java runtime provides tokens, prediction and parse trees for
ANTLR-generated parsers. Its Maven version is kept distinct so parsers can
select the runtime from the release that generated them.

%prep
%autosetup -n antlr4-%{version}

%pom_remove_plugin :maven-source-plugin runtime/Java
%pom_remove_plugin :maven-javadoc-plugin runtime/Java
%pom_remove_plugin us.bryon:graphviz-maven-plugin runtime/Java

%mvn_compat_version org.antlr:antlr4-master %{version}
%mvn_compat_version org.antlr:antlr4-runtime %{version}

%check
runtime=runtime/Java/target/antlr4-runtime-%{version}.jar
java --class-path "$runtime" %{SOURCE1} %{version}
unzip -p "$runtime" META-INF/MANIFEST.MF > runtime/Java/target/check-manifest
grep -F 'Bundle-SymbolicName: org.antlr.antlr4-runtime' runtime/Java/target/check-manifest
grep -F 'Export-Package: org.antlr.v4.runtime' runtime/Java/target/check-manifest
grep -F 'Automatic-Module-Name: org.antlr.antlr4.runtime' runtime/Java/target/check-manifest

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
