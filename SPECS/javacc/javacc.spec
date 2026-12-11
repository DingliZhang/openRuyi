# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javacc
Version:        7.0.13
Release:        %autorelease
Summary:        Java parser and lexical analyzer generator
License:        BSD-3-Clause
URL:            https://javacc.github.io/javacc/
VCS:            git:https://github.com/javacc/javacc.git
#!RemoteAsset:  sha256:d1bfebb4ca9261c5c3b16b00280b3278a41b193ca8503f2987f72de453bf99c6
Source0:        https://codeload.github.com/javacc/javacc/tar.gz/refs/tags/javacc-%{version}#/javacc-%{version}.tar.gz
# Upstream release output provides the generated parser source files.
#!RemoteAsset:  sha256:3c062dd69ea40a8d2c93e2a62f6f3647cd611914abbf51bf2e4865c8d51e5427
Source1:        https://maven.aliyun.com/repository/central/net/java/dev/javacc/javacc/%{version}/javacc-%{version}-sources.jar
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)

%description
JavaCC generates Java parsers and lexical analyzers from grammar files.
It also includes JJTree for adding syntax tree generation and JJDoc for
producing grammar documentation.

%prep
%autosetup -n javacc-javacc-%{version}

find bootstrap lib -type f -name '*.jar' -delete
# Add only source files generated from the release's three grammars.
unzip -q -n %{SOURCE1} 'org/javacc/parser/*.java' 'org/javacc/jjtree/*.java' \
    'org/javacc/utils/*.java' -d src/main/java
%pom_remove_plugin org.codehaus.mojo:javacc-maven-plugin
# Nexus staging is only used to publish the central release.
%pom_remove_plugin org.sonatype.plugins:nexus-staging-maven-plugin
%pom_remove_plugin org.codehaus.mojo:cobertura-maven-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:argLine"
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:forkMode"
sed -i -e 's/<tasks>/<target>/' -e 's|</tasks>|</target>|' pom.xml

%build -p
%mvn_file :javacc javacc/javacc

%install -a
install -d %{buildroot}%{_bindir}
for command in javacc jjtree jjdoc; do
    %jpackage_script "$command" '' '' javacc/javacc "$command" true
done

%check
test "$(java -cp target/javacc-%{version}.jar javacc -version)" = "%{version}"
install -d target/regenerated-parser
java -cp target/javacc-%{version}.jar javacc -OUTPUT_DIRECTORY=target/regenerated-parser \
    src/main/javacc/JavaCC.jj
test -s target/regenerated-parser/JavaCCParser.java

%files -f .mfiles
%doc README.md
%license LICENSE
%{_bindir}/javacc
%{_bindir}/jjtree
%{_bindir}/jjdoc

%changelog
%autochangelog
