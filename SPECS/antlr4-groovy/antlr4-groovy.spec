# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           antlr4-groovy
Version:        4.13.2.23
Release:        %autorelease
Summary:        ANTLR 4 fork with grammar extensions used by Groovy
License:        BSD-3-Clause
URL:            https://github.com/daniellansun/antlr4
VCS:            git:https://github.com/daniellansun/antlr4.git
#!RemoteAsset:  sha256:2f1332a3a2d30800df6b39b8f8572f03d6e298d75fe778a8b403116057f74f66
Source0:        https://codeload.github.com/daniellansun/antlr4/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.carrotsearch:hppc)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.webguys:string-template-maven-plugin)
BuildRequires:  mvn(org.abego.treelayout:org.abego.treelayout.core)
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.antlr:antlr3-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.twdata.maven:mojo-executor)

%description
The Groovy grammar uses Daniel Sun's ANTLR 4 fork, which supports
baseContext and shared alternative labels. This package provides the
generator, annotations and runtime using the me.sunlan Maven coordinates.

%prep
%autosetup -n antlr4-%{version}
rm runtime/Java/lib/org.abego.treelayout.core.jar
%pom_remove_parent
%pom_xpath_remove "pom:module[.!='runtime/Java' and .!='runtime/JavaAnnotations' and .!='tool']"
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :antlr4-testgen-maven-plugin tool
%pom_xpath_remove "pom:dependency[pom:scope='test']" runtime/Java tool
# Use system HPPC directly and generate XPathLexer with the fork itself.
%pom_xpath_remove pom:profiles runtime/Java tool
%pom_remove_plugin :antlr4-maven-plugin runtime/Java
%pom_remove_plugin :maven-shade-plugin runtime/Java
%pom_remove_plugin :maven-antrun-plugin runtime/Java

%build -p
# XPathLexer needs the generator and the generator needs the runtime.
# Omit XPath only in the temporary build used to generate the lexer.
mkdir bootstrap
cp -a pom.xml tool runtime bootstrap/
tree=bootstrap/runtime/Java/src/org/antlr/v4/runtime/tree
rm -r "$tree/xpath"
sed -i -e '/^import .*tree.xpath.XPath;/d' \
    -e '/^\t@NotNull$/ { N; /findAll(/s/.*\n//; }' \
    -e '/public List<ParseTreeMatch> findAll(/,/^\t}/d' "$tree/pattern/ParseTreePattern.java"
xmvn --offline --batch-mode -f bootstrap/pom.xml -Dmaven.test.skip=true -Dmaven.compiler.release=8 compile
cp=$(xmvn-resolve -c com.carrotsearch:hppc com.ibm.icu:icu4j org.antlr:{antlr-runtime,ST4} \
    org.abego.treelayout:org.abego.treelayout.core)
for module in tool runtime/Java runtime/JavaAnnotations; do
    cp="$PWD/bootstrap/$module/target/classes:$cp"
done
(
    cd runtime/Java/src/org/antlr/v4/runtime/tree/xpath
    java -cp "$cp" org.antlr.v4.Tool -package org.antlr.v4.runtime.tree.xpath XPathLexer.g4
)

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
