# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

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
%if %{with bootstrap}
# The bootstrap scanner generator uses the 1.7 template substitution order.
# The generated scanner reads the current LexScan grammar.
#!RemoteAsset:  sha256:f0711163c66a0de3a1f5fd8dd664cef48db641ab2224bb7341844645110506f4
Source2:        https://raw.githubusercontent.com/jflex-de/jflex/v1.7.0/jflex/src/main/jflex/skeleton.nested
%endif
BuildArch:      noarch

# JFlex and CUP generate one another's parsers.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  java-cup
BuildRequires:  jflex
%endif
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.value:auto-value)
BuildRequires:  mvn(com.google.auto.value:auto-value-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)

%if %{with bootstrap}
# Bootstrap also overrides the maven build system. Keep the regular
# distribution macros for the entire reactor.
%undefine jpb_env
%endif

%description
JFlex generates Java lexical analyzers from regular expressions. It
supports Unicode, multiple lexical states and CUP parser integration.

%global jflex_version %{version}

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
%autosetup -a 1
find . -name '*.jar' -delete
# JFlex 1.9 consumes a separately published CUP generator and runtime.
# Build both from the CUP sources and preserve the distribution coordinates.
mkdir -p cup/{cup,cup_runtime}/src/main/java/java_cup
cp -a cup-%{cup_commit}/src/java_cup/. cup/cup/src/main/java/java_cup/
mv cup/cup/src/main/java/java_cup/runtime cup/cup_runtime/src/main/java/java_cup/
for part in cup cup_runtime; do
    cat > "cup/$part/pom.xml" <<EOF
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>de.jflex</groupId>
    <artifactId>jflex-parent</artifactId>
    <version>%{jflex_version}</version>
    <relativePath>../../pom.xml</relativePath>
  </parent>
  <artifactId>$part</artifactId>
  <version>0.11b</version>
</project>
EOF
done
%pom_xpath_inject pom:modules '<module>cup/cup_runtime</module><module>cup/cup</module>'
%pom_add_dep de.jflex:cup_runtime:0.11b cup/cup
%pom_add_dep org.apache.ant:ant cup/cup
%pom_change_dep -r com.github.vbmacher:java-cup-runtime de.jflex:cup_runtime:0.11b
%pom_change_dep -r com.github.vbmacher:java-cup de.jflex:cup:0.11b

# The benchmarks require JMH. Seed LexScan with the bootstrap generator.
%pom_disable_module benchmark
%pom_xpath_set "pom:plugin[pom:artifactId='cup-maven-plugin']/pom:version" 1.3
%pom_remove_plugin :jflex-maven-plugin jflex
%pom_remove_plugin :maven-shade-plugin jflex
%pom_remove_plugin :maven-enforcer-plugin jflex-maven-plugin
%pom_remove_plugin -r :maven-site-plugin

%mvn_package :cup java-cup
%mvn_package :cup_runtime java-cup
%mvn_package ":*-maven-plugin" maven-plugin
%mvn_package :jflex-testsuite-parent maven-plugin

%build
# Seed only the mutually dependent grammars. The reactor builds CUP and
# runs its own Maven plugin to generate JFlex's LexParse parser.
dest=cup/cup/src/main/java/java_cup
%if %{with bootstrap}
generators=%{_libexecdir}/javapackages-bootstrap
skeleton=%{SOURCE2}
%else
generators=%{_bindir}
skeleton=jflex/src/main/jflex/skeleton.nested
%endif
"$generators/cup" -interface -nonterms -destdir "$dest" cup-%{cup_commit}/cup/parser.cup
"$generators/jflex" -d "$dest" cup-%{cup_commit}/flex/Lexer.jflex
"$generators/jflex" -d jflex/src/main/java/jflex --skel "$skeleton" jflex/src/main/jflex/LexScan.flex
%mvn_build -j -f -- -P!error-prone,!format-java -Dmaven.compiler.release=8

%install
%mvn_install
%jpackage_script -h jflex.Main '' '' jflex/jflex:jflex/cup_runtime jflex true
%jpackage_script -h -c cup java_cup.Main '' '' jflex/cup:jflex/cup_runtime cup true

%files -f .mfiles
%doc README.md
%license jflex/doc/COPYRIGHT
%{_bindir}/jflex

%files -n java-cup -f .mfiles-java-cup
%doc cup-%{cup_commit}/manual.html
%license cup-%{cup_commit}/licence.txt
%{_bindir}/cup

%files maven-plugin -f .mfiles-maven-plugin
%license jflex/doc/COPYRIGHT

%changelog
%autochangelog
