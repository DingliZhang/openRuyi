# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global seed_commit 3b85d65e16f1db6aedd5983691de7cc62db83c5e

Name:           javacc
Version:        7.0.13
Release:        %autorelease
Summary:        Java parser and lexical analyzer generator
License:        BSD-3-Clause
URL:            https://javacc.github.io/javacc/
VCS:            git:https://github.com/javacc/javacc.git
#!RemoteAsset:  sha256:d1bfebb4ca9261c5c3b16b00280b3278a41b193ca8503f2987f72de453bf99c6
Source0:        https://codeload.github.com/javacc/javacc/tar.gz/refs/tags/javacc-%{version}#/javacc-%{version}.tar.gz
# Last upstream revision with the generated parser sources checked in.
#!RemoteAsset:  sha256:2ba80967db171dff5da514c749bf59ab9c39d1a9378a324c62fe41527f684c4f
Source1:        https://codeload.github.com/javacc/javacc/tar.gz/%{seed_commit}#/javacc-%{seed_commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  ant
BuildRequires:  tar
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)

%description
JavaCC generates Java parsers and lexical analyzers from grammar files.
It also includes JJTree for adding syntax tree generation and JJDoc for
producing grammar documentation.

%prep
%autosetup -n javacc-javacc-%{version}

find bootstrap lib -type f -name '*.jar' -delete
mkdir -p seed/classes
tar -xf %{SOURCE1} -C seed --strip-components=1 javacc-%{seed_commit}/src/main
sed -i 's/<java classname=/<java failonerror="true" classname=/' build.xml
%pom_remove_plugin org.codehaus.mojo:javacc-maven-plugin
# Nexus staging is only used to publish the central release.
%pom_remove_plugin org.sonatype.plugins:nexus-staging-maven-plugin
%pom_remove_plugin org.codehaus.mojo:cobertura-maven-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:argLine"
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:forkMode"
sed -i -e 's/<tasks>/<target>/' -e 's|</tasks>|</target>|' pom.xml

%build -p
# Compile the seed from source, then regenerate all three grammars with
# the release itself. Only the latter sources go into the Maven build.
find seed/src/main/java -name '*.java' | sort > seed/sources
javac --release 8 -encoding UTF-8 -cp "$(build-classpath junit)" -d seed/classes @seed/sources
ant -Dparam-jar="$PWD/seed/classes:$PWD/seed/src/main/resources" compile-sub
mv classes seed/release
rm -r src/main/generated-sources
ant -Dparam-jar="$PWD/seed/release" compile-sub
cp -a src/main/generated-sources/org src/main/java/
rm -r classes seed src/main/generated-sources

%mvn_file :javacc javacc/javacc

%install -a
install -d %{buildroot}%{_bindir}
for command in javacc jjtree jjdoc; do
    %jpackage_script "$command" '' '' javacc/javacc "$command" true
done

%check
install -d target/regenerated-parser
java -cp target/javacc-%{version}.jar javacc -OUTPUT_DIRECTORY=target/regenerated-parser \
    src/main/javacc/JavaCC.jj

%files -f .mfiles
%doc README.md
%license LICENSE
%{_bindir}/javacc
%{_bindir}/jjtree
%{_bindir}/jjdoc

%changelog
%autochangelog
