# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           beanshell
Version:        3.0.0
Release:        %autorelease
Summary:        Java source interpreter and scripting engine
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://beanshell.github.io/
VCS:            git:https://github.com/beanshell/beanshell.git
#!RemoteAsset:  sha256:9bb1350f3770c3125e7b9a68afe1c0dbf8fbc6afddd6ba18d5d402c2cbee2088
Source0:        https://codeload.github.com/beanshell/beanshell/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  javacc
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
Provides:       bundled(objectweb-asm)

%description
BeanShell evaluates Java source code and scripts. This package includes
the BeanShell interpreter and JSR-223 scripting engine.

%prep
%autosetup
# Generate with the distribution JavaCC 7. Its exception API has no
# location arrays or location string, both optional in BeanShell 3.
%pom_remove_plugin :javacc-maven-plugin
%pom_remove_plugin :maven-clean-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :exec-maven-plugin
install -d generated
jjtree -OUTPUT_DIRECTORY=generated src/main/jjtree/bsh.jjt
javacc -OUTPUT_DIRECTORY=generated generated/bsh.jj
sed -i -e 's/generateParseException("")/generateParseException()/g' \
    -e 's/new ParseException(token, exptokseq, tokenImage)/new ParseException(token, exptokseq, new String[exptokseq.length][], tokenImage, null)/' \
    generated/Parser.java
# The interpreter supplies its own AST node classes.
for source in generated/*.java; do
    if [ ! -f "src/main/java/bsh/${source##*/}" ]; then
        cp -p "$source" src/main/java/bsh/
    fi
done

%mvn_alias :bsh bsh:bsh org.beanshell:bsh org.apache-extras.beanshell:bsh

%files -f .mfiles
%doc README.md MIGRATION.md
%license LICENSE NOTICE src/main/resources/META-INF/licenses/ASM-LICENSE.txt

%changelog
%autochangelog
