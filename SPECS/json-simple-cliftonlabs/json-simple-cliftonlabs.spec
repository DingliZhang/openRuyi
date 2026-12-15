# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           json-simple-cliftonlabs
Version:        3.0.2
Release:        %autorelease
Summary:        JSON parser and serializer for Java
License:        Apache-2.0
URL:            https://github.com/cliftonlabs/json-simple
VCS:            git:https://github.com/cliftonlabs/json-simple.git
#!RemoteAsset:  sha256:c46cfd891cf79bdaa255d047a4604cd0608d3f8d04cfef4f16dec166587391e1
Source0:        https://codeload.github.com/cliftonlabs/json-simple/tar.gz/refs/tags/json-simple-%{version}#/json-simple-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(de.jflex:jflex-maven-plugin)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
CliftonLabs JSON Simple reads, writes, and manipulates JSON values in Java.
It supports streaming input and decimal values without a large runtime.

%prep
%autosetup -n json-simple-json-simple-%{version}
%pom_remove_plugin :maven-compiler-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :nexus-staging-maven-plugin

# Preserve the upstream generate execution with the current artifact name.
%pom_xpath_set "pom:plugin[pom:groupId='de.jflex']/pom:artifactId" jflex-maven-plugin
%pom_xpath_set "pom:plugin[pom:groupId='de.jflex']/pom:version" any
%pom_xpath_remove "pom:plugin[pom:groupId='de.jflex']//pom:outputDirectory"
# JLex compatibility selects a 7-bit table for this Unicode grammar.
%pom_xpath_remove "pom:plugin[pom:groupId='de.jflex']//pom:jlex"
# Regenerate the checked-in lexer under target/generated-sources.
rm src/main/java/com/github/cliftonlabs/json_simple/Yylex.java
# JFlex 1.7 uses packed transition tables.
sed -i '/^%%table/d' src/main/lex/jsonstrict.lex
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE

sed -i 's/\r$//' README

%files -f .mfiles
%doc README
%license LICENSE

%changelog
%autochangelog
