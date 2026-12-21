# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global cup_commit c35ed3ab0cde2310af9b01321c930349c7c797e2

Name:           jflex
Version:        1.9.1
Release:        %autorelease
Summary:        Scanner generator for Java
License:        BSD-3-Clause AND SMLNJ
URL:            https://jflex.de/
VCS:            git:https://github.com/jflex-de/jflex.git
#!RemoteAsset:  sha256:9ea152c2d9feb33b51eee2a48002bad3cebfc10d0fbe4eee4097c0da3777f4d1
Source0:        https://codeload.github.com/jflex-de/jflex/tar.gz/refs/tags/v%{version}#/jflex-v%{version}.tar.gz
#!RemoteAsset:  sha256:ed25f020c3eedad02d7bea4ce9fd845ca312e7433ddfa6405769502c3353dab2
Source1:        https://codeload.github.com/DrMichaelPetter/cup/tar.gz/%{cup_commit}#/cup-%{cup_commit}.tar.gz
BuildArch:      noarch

# Use JUnit assertions in the CUP plugin tests.
Patch0:         2000-use-junit-in-cup-plugin-tests.patch

# JFlex and CUP generate one another's parsers. Use only their generators
# from bootstrap, and build the release with the distribution Maven stack.
BuildRequires:  javapackages-bootstrap
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.mockito:mockito-core)

# Bootstrap also overrides the maven build system. Keep the regular
# distribution macros for the entire reactor.
%undefine jpb_env

%description
JFlex generates Java lexical analyzers from regular expressions. It
supports Unicode, multiple lexical states and CUP parser integration.

%package -n java-cup
Version:        0.11b
Summary:        CUP parser generator and runtime for Java
License:        SMLNJ

%description -n java-cup
CUP generates LALR parsers in Java from context-free grammars.

%package maven-plugin
Summary:        Maven plugins for generating scanners and parsers

%description maven-plugin
Generate Java scanners and parsers during the Maven generate-sources phase.

%prep
%autosetup -p1 -a 1
find . -name '*.jar' -delete
# The upstream CUP module normally unpacks a prebuilt generator.
# Build CUP and its runtime from the same 0.11b revision. Empty productions
# use SymbolFactory.newSymbol(String, int, Symbol, Object).
%pom_remove_plugin :maven-install-plugin cup/cup
%pom_remove_plugin :maven-dependency-plugin cup/cup
%pom_add_dep 'de.jflex:cup_runtime:${project.version}' cup/cup
%pom_add_dep org.apache.ant:ant cup/cup
install -d cup/cup/src/main/java
cp -a cup-%{cup_commit}/src/java_cup cup/cup/src/main/java/
rm -r cup/cup_runtime/src/main/java/java_cup/runtime
mv cup/cup/src/main/java/java_cup/runtime cup/cup_runtime/src/main/java/java_cup/
sed -i 's/+ version_str/+ "v0.11b 20150326 (SVN rev 65)"/' cup/cup/src/main/java/java_cup/version.java

# Truth would pull in JSON Simple, which uses the JFlex plugin.
%pom_remove_dep com.google.truth:truth cup-maven-plugin
# The JDK compiler module supplies the former tools.jar classes.
%pom_remove_dep sun.jdk:tools testsuite/jflex-testsuite-maven-plugin
%pom_remove_plugin :jflex-maven-plugin jflex
%pom_remove_plugin :maven-shade-plugin jflex
%pom_remove_plugin :maven-enforcer-plugin jflex-maven-plugin
# Inherit the JUnit version from the parent so Surefire selects JUnit 4.
%pom_xpath_inject pom:project/pom:dependencies '
  <dependency>
    <groupId>junit</groupId>
    <artifactId>junit</artifactId>
    <scope>test</scope>
  </dependency>' jflex-maven-plugin
%pom_remove_plugin -r :maven-site-plugin
sed -i '/^%%inputstreamctor/d' jflex/src/main/jflex/LexScan.flex

%mvn_package :cup-parent java-cup
%mvn_package :cup java-cup
%mvn_package :cup_runtime java-cup
%mvn_package ":*-maven-plugin" maven-plugin
%mvn_package :jflex-testsuite-parent maven-plugin

%build
# Seed only the mutually dependent grammars. The reactor builds CUP and
# runs its own Maven plugin to generate JFlex's LexParse parser.
dest=cup/cup/src/main/java/java_cup
%{_libexecdir}/javapackages-bootstrap/cup -interface -nonterms -destdir "$dest" cup-%{cup_commit}/cup/parser.cup
%{_libexecdir}/javapackages-bootstrap/jflex -d "$dest" cup-%{cup_commit}/flex/Lexer.jflex
%{_libexecdir}/javapackages-bootstrap/jflex -d jflex/src/main/java/jflex --skel jflex/src/main/jflex/skeleton.nested jflex/src/main/jflex/LexScan.flex
%mvn_build -j -f -- -P!error-prone,!format-java,!check-format-java -Djflex.jdk.version=1.8 -Dmaven.compiler.release=8

%install
%mvn_install
%jpackage_script -h jflex.Main '' '' jflex/jflex:jflex/cup_runtime jflex true
%jpackage_script -h -c cup java_cup.Main '' '' jflex/cup:jflex/cup_runtime cup true

%files -f .mfiles
%doc README.md
%license jflex/COPYRIGHT
%{_bindir}/jflex

%files -n java-cup -f .mfiles-java-cup
%doc cup-%{cup_commit}/manual.html
%license cup-%{cup_commit}/licence.txt cup/LICENSE
%{_bindir}/cup

%files maven-plugin -f .mfiles-maven-plugin
%license jflex/COPYRIGHT

%changelog
%autochangelog
