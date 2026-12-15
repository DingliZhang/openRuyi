# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           antlr
Version:        4.13.2
Release:        %autorelease
Summary:        ANTLR 4 lexer and parser generator
License:        BSD-3-Clause
URL:            https://www.antlr.org/
VCS:            git:https://github.com/antlr/antlr4.git
#!RemoteAsset:  sha256:9f18272a9b32b622835a3365f850dd1063d60f5045fb1e12ce475ae6e18a35bb
Source0:        https://github.com/antlr/antlr4/archive/refs/tags/%{version}.tar.gz#/antlr4-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(com.webguys:string-template-maven-plugin)
BuildRequires:  mvn(org.abego.treelayout:org.abego.treelayout.core)
BuildRequires:  mvn(org.antlr:ST4)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.antlr:antlr3-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-compiler-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
BuildRequires:  mvn(org.twdata.maven:mojo-executor)
Requires:       %{name}-runtime = %{version}-%{release}
Requires:       javapackages-tools

%description
ANTLR generates lexers and parsers from grammars. The Java tool produces
recognizers, parse tree listeners and visitors for multiple target languages.

%package runtime
Summary:        Java runtime for ANTLR 4 parsers

%description runtime
Runtime classes used by parsers generated for Java and the ANTLR parent POM.

%package maven-plugin
Summary:        Generate parsers from ANTLR 4 grammars in Maven projects
Requires:       %{name} = %{version}-%{release}

%description maven-plugin
The Maven plugin runs the ANTLR tool during the generate-sources phase.

%prep
%autosetup -n antlr4-%{version}
rm runtime/Java/lib/org.abego.treelayout.core.jar

# The Sonatype publishing parent and documentation goals are not needed.
%pom_remove_parent
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin runtime/Java tool
%pom_remove_plugin :graphviz-maven-plugin runtime/Java

%pom_disable_module runtime-testsuite
%pom_disable_module tool-testsuite
%pom_remove_plugin :takari-lifecycle-plugin antlr4-maven-plugin
%pom_remove_dep :takari-plugin-testing antlr4-maven-plugin

%mvn_package :antlr4-master runtime
%mvn_package :antlr4-runtime runtime
%mvn_package :antlr4 __default
%mvn_package :antlr4-maven-plugin maven-plugin
%mvn_compat_version org.antlr:antlr4-master "" %{version}
%mvn_compat_version org.antlr:antlr4-runtime "" %{version}

%install -a
%jpackage_script org.antlr.v4.Tool "" "" %{name}/antlr4-complete antlr4 true

%files -f .mfiles
%doc README.md
%license LICENSE.txt
%{_bindir}/antlr4

%files runtime -f .mfiles-runtime
%license LICENSE.txt

%files maven-plugin -f .mfiles-maven-plugin
%license LICENSE.txt

%changelog
%autochangelog
