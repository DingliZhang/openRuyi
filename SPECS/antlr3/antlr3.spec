# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global antlr_version 3.5.3
%global st_version 4.3.4

Name:           antlr3
Version:        %{antlr_version}
Release:        %autorelease
Summary:        ANTLR 3 Java parser generator, gUnit and Maven plugins
License:        BSD-3-Clause
URL:            https://www.antlr3.org/
VCS:            git:https://github.com/antlr/antlr3.git
#!RemoteAsset:  sha256:a0892bcf164573d539b930e57a87ea45333141863a0dd3a49e5d8c919c8a58ab
Source0:        https://codeload.github.com/antlr/antlr3/tar.gz/refs/tags/%{antlr_version}#/antlr3-%{antlr_version}.tar.gz
#!RemoteAsset:  sha256:d0812192d581e51108ad053278e54415e043cf903d8ba0297789bfd16f8314dc
Source1:        https://codeload.github.com/antlr/stringtemplate4/tar.gz/refs/tags/ST4-%{st_version}#/stringtemplate4-%{st_version}.tar.gz
# This upstream distribution contains the complete source of a self-hosting
# generator. Only its Java sources and templates are used, never the binaries.
#!RemoteAsset:  sha256:6b830d989c0729df291d88ac99a4e889988e5cc418bc3c659264e8eb9286db82
Source2:        https://www.antlr3.org/download/antlr-3.1.2.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Synchronize lookups with lazy group loading when templates have default arguments.
Patch2001:      2001-publish-fully-loaded-templates.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(antlr:antlr)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.antlr:stringtemplate)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-compiler-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
BuildRequires:  tar
Requires:       javapackages-tools

%description
The ANTLR 3 grammar compiler generates recognizers for text and tree
languages. It includes gUnit, plugins for Maven and a Maven archetype.

%package runtime
Summary:        Java runtime for ANTLR 3 generated parsers
Requires:       mvn(org.antlr:stringtemplate)

%description runtime
Java interfaces, streams, tokens, tree utilities and support classes
used by parsers generated with ANTLR 3.

%package -n stringtemplate
Version:        %{st_version}
Summary:        StringTemplate 4 template engine for Java

%description -n stringtemplate
StringTemplate 4 renders text using templates and structured data. The
ANTLR 3 and ANTLR 4 tools use it to generate source code.

%package complete
Summary:        Standalone ANTLR 3 archives
License:        BSD-3-Clause AND ANTLR-PD

%description complete
Self-contained ANTLR tool archives with the upstream shaded classifiers.

%prep
%autosetup -n antlr3-%{antlr_version} -a 1 -p1
mv stringtemplate4-ST4-%{st_version} ST4
%pom_xpath_inject pom:project/pom:modules '<module>ST4</module>'
%pom_xpath_set pom:properties/pom:st4.version %{st_version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
# The tool and ST4 must be generated before their own Maven plugin exists.
%pom_remove_plugin :antlr3-maven-plugin tool ST4
# The released plugin declares the tool twice. Keep the reactor version.
%pom_xpath_remove "pom:dependency[pom:groupId='org.antlr' and pom:artifactId='antlr' and pom:version='%{antlr_version}']" antlr3-maven-plugin
%pom_xpath_remove -rf "pom:dependency[pom:scope='test']" antlr3-maven-plugin gunit-maven-plugin
# The released archetype is a resource JAR including both descriptors.
%pom_xpath_set pom:project/pom:packaging jar antlr3-maven-archetype
%pom_xpath_remove pom:build/pom:extensions antlr3-maven-archetype
%pom_remove_plugin :maven-archetype-plugin antlr3-maven-archetype
# Preserve template expressions and binary resources without filtering.
%pom_xpath_remove pom:build/pom:resources/pom:resource/pom:filtering
sed -i 's/^antlr.version=.*/antlr.version=%{antlr_version}/' tool/src/main/resources/org/antlr/antlr.properties
%pom_xpath_set pom:createSourcesJar false antlr-complete
# Keep the licenses of the exact libraries used to shade the complete JAR.
cp -p %{_licensedir}/antlr/LICENSE.txt antlr2-LICENSE.txt
cp -p %{_licensedir}/stringtemplate-3/LICENSE.txt ST3-LICENSE.txt
cp -p gunit/LICENSE.txt gunit-LICENSE.txt
cp -p ST4/LICENSE.txt ST4-LICENSE.txt

# Keep the old generator isolated from the release reactor.
mkdir bootstrap
tar -xf %{SOURCE2} -C bootstrap --strip-components=1 \
    antlr-3.1.2/src/main antlr-3.1.2/runtime/Java/src
# Empty delegate lists can be null. Emit the return type and EOF accessor
# expected by the current runtime in the temporary generated classes.
sed -i 's/delegates.removeAll(direct);/if (direct != null) delegates.removeAll(direct);/' \
    bootstrap/src/main/java/org/antlr/tool/CompositeGrammar.java
templates=bootstrap/src/main/resources/org/antlr/codegen/templates/Java
sed -i 's/public Object getTree()/public <ASTLabelType> getTree()/' "$templates/AST.stg"
sed -i 's/Token.EOF_TOKEN/getEOFToken()/' "$templates/Java.stg"

%mvn_file :ST4 stringtemplate/ST4
%mvn_package :antlr-master runtime
%mvn_package :antlr-runtime runtime
%mvn_package :ST4 stringtemplate
%mvn_package :antlr-complete complete
%mvn_package :antlr-complete:jar:no-st3 complete

%build -p
cp=$(build-classpath antlr/antlr stringtemplate-3/stringtemplate)
mkdir -p bootstrap/classes seed/{tool,st,classes}
find bootstrap/runtime/Java/src bootstrap/src/main -name '*.java' ! -path '*/gunit/*' | sort > bootstrap/sources
javac --release 8 -encoding UTF-8 -cp "$cp" -d bootstrap/classes @bootstrap/sources
generator="$PWD/bootstrap/classes:$PWD/bootstrap/src/main/resources:$cp"
out="$PWD/seed"
pushd tool/src/main/antlr3/org/antlr/grammar/v3
java -cp "$generator" org.antlr.Tool -o "$out/tool" *.g
popd
pushd ST4/src/org/stringtemplate/v4/compiler
java -cp "$generator" org.antlr.Tool -o "$out/st" -lib . STParser.g Group.g CodeGenerator.g
popd
rm -r bootstrap

# Regenerate both grammars with the actual release, without the bootstrap classes.
find seed/tool seed/st runtime/Java/src/main/java tool/src/main/java ST4/src -name '*.java' | sort > seed/sources
javac --release 8 -encoding UTF-8 -cp "$cp" -d seed/classes @seed/sources
cp="$PWD/seed/classes:$PWD/tool/src/main/resources:$cp"
out="$PWD/tool/src/main/java/org/antlr/grammar/v3"
mkdir -p "$out"
pushd tool/src/main/antlr3/org/antlr/grammar/v3
java -cp "$cp" org.antlr.Tool -o "$out" *.g
popd
pushd ST4/src/org/stringtemplate/v4/compiler
java -cp "$cp" org.antlr.Tool -lib . *.g
popd
rm -r seed

%install -a
%jpackage_script org.antlr.Tool "" "" %{name}/antlr:%{name}/antlr-runtime:stringtemplate/ST4:stringtemplate-3/stringtemplate:antlr/antlr antlr3

%files -f .mfiles
%doc README.txt
%license tool/LICENSE.txt gunit-LICENSE.txt
%{_bindir}/antlr3

%files runtime -f .mfiles-runtime
%license tool/LICENSE.txt

%files -n stringtemplate -f .mfiles-stringtemplate
%doc ST4/README.md
%license ST4/LICENSE.txt

%files complete -f .mfiles-complete
%license tool/LICENSE.txt gunit-LICENSE.txt ST4-LICENSE.txt ST3-LICENSE.txt antlr2-LICENSE.txt

%changelog
%autochangelog
