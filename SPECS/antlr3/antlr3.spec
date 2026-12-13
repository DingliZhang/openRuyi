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
# Licenses for the two libraries embedded in the full shaded archive.
#!RemoteAsset:  sha256:853aeb021aef7586bda29e74a6b03006bcb565a755c86b66032d8ec31b67dbb9
Source3:        https://www.antlr2.org/download/antlr-2.7.7.tar.gz
#!RemoteAsset:  sha256:3a0adbb7510c2822ca515c635e1ff1469b3ac78f6d2072e48478876b9191de20
Source4:        https://www.stringtemplate.org/download/stringtemplate-3.2.1.tar.gz
# Match the diagnostic to the grammar input regardless of set iteration order.
Patch2000:      2000-order-independent-dfa-test.patch
# Synchronize lookups with lazy group loading when templates have default arguments.
Patch2001:      2001-publish-fully-loaded-templates.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  java
BuildRequires:  maven-local
BuildRequires:  mvn(antlr:antlr)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.antlr:stringtemplate)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-compiler-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:9)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
BuildRequires:  tar
BuildRequires:  xorg-server-xvfb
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

%package -n stringtemplate4
Version:        %{st_version}
Summary:        StringTemplate 4 template engine for Java

%description -n stringtemplate4
StringTemplate 4 renders text using templates and structured data. The
ANTLR 3 and ANTLR 4 tools use it to generate source code.

%package complete
Summary:        Standalone ANTLR 3 archives
License:        BSD-3-Clause AND ANTLR-PD

%description complete
Self-contained ANTLR tool archives with the upstream shaded classifiers.

%prep
%autosetup -a 1 -p1
mv stringtemplate4-ST4-%{st_version} ST4
%pom_xpath_inject pom:project/pom:modules '<module>ST4</module>'
%pom_xpath_set pom:properties/pom:st4.version %{st_version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
# The tool and ST4 must be generated before their own Maven plugin exists.
%pom_remove_plugin :antlr3-maven-plugin tool ST4
# Neither plugin has tests importing the Takari harness in this release.
%pom_remove_dep :takari-plugin-testing antlr3-maven-plugin gunit-maven-plugin
%pom_change_dep org.apache.maven.shared:maven-plugin-testing-harness \
    org.apache.maven.plugin-testing:maven-plugin-testing-harness:3.3.0:test antlr3-maven-plugin gunit-maven-plugin
# The released archetype is a resource JAR including both descriptors.
%pom_xpath_set pom:project/pom:packaging jar antlr3-maven-archetype
%pom_xpath_remove pom:build/pom:extensions antlr3-maven-archetype
%pom_remove_plugin :maven-archetype-plugin antlr3-maven-archetype
# Preserve template expressions and binary resources without filtering.
%pom_xpath_remove pom:build/pom:resources/pom:resource/pom:filtering
sed -i 's/^antlr.version=.*/antlr.version=%{antlr_version}/' tool/src/main/resources/org/antlr/antlr.properties
# ST4's test JAR contains only .st and .stg resources. Its original
# path is relative to the ST4 checkout, now a reactor subdirectory.
%pom_xpath_set pom:additionalClasspathElement '${project.basedir}/test/test.jar' ST4
tests=ST4/test/org/stringtemplate/v4/test
# Compile the test fixtures with a release supported by the system JDK.
sed -i 's/"-source", "1.6", "-target", "1.6"/"--release", "8"/' "$tests/BaseTest.java"
# JDK 25's English CLDR formats use a narrow no-break space before AM
# and a comma between the long date and time.
sed -i -e 's/2005 at 12:00:00 AM/2005, 12:00:00 AM/' \
    -e 's/12:00 AM/12:00\\u202fAM/g; s/12:00:00 AM/12:00:00\\u202fAM/g' "$tests/TestRenderers.java"

# The DFA serializer walks hash sets of commutative operands. Match
# their JDK 25 traversal order while checking every edge and predicate.
tests=tool/src/test/java/org/antlr/test
sed -i -e 's/p1a||p1/p1||p1a/g' -e 's/p1a&&p1/p1\&\&p1a/g' \
    -e 's/(b||a)&&c/c\&\&(a||b)/g' -e 's/p3||p2/p2||p3/g' \
    -e 's/q||p/p||q/g' -e 's/r&&q/q\&\&r/g' -e 's/s&&q/q\&\&s/g' \
    "$tests/TestSemanticPredicates.java"
# In each topological order only the independent siblings change places.
sed -i -e 's/D, G, A, B, C/D, A, B, G, C/' \
    -e 's/Java.tokens, Ref.g, Def.g/Java.tokens, Def.g, Ref.g/' \
    -e 's/JavaParser.g, Ref.g, Def.g/Def.g, JavaParser.g, Ref.g/' \
    "$tests/TestTopologicalSort.java"

%pom_xpath_set pom:createSourcesJar false antlr-complete
tar -xOf %{SOURCE3} antlr-2.7.7/LICENSE.txt > antlr2-LICENSE.txt
tar -xOf %{SOURCE4} stringtemplate-3.2.1/LICENSE.txt > ST3-LICENSE.txt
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

%mvn_file :ST4 stringtemplate4/ST4
%mvn_package :antlr-master antlr3-runtime
%mvn_package :antlr-runtime antlr3-runtime
%mvn_package :ST4 stringtemplate4
%mvn_package :antlr-complete antlr3-complete
%mvn_package :antlr-complete:jar:no-st3 antlr3-complete

%build -p
cp=$(build-classpath antlr stringtemplate/stringtemplate)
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

# ST4 checks its Swing inspector on a real display.
Xvfb -nolisten tcp -displayfd 3 3>display &
server=$!
trap 'kill "$server" || :' EXIT
for i in {1..100}; do
    test -s display && break
    kill -0 "$server"
    sleep 0.1
done
test -s display
export DISPLAY=:$(cat display)

%install -a
%jpackage_script org.antlr.Tool "" "" antlr3/antlr:antlr3/antlr-runtime:stringtemplate4/ST4:stringtemplate/stringtemplate:antlr antlr3

%files -f .mfiles
%doc README.txt
%license tool/LICENSE.txt gunit-LICENSE.txt
%{_bindir}/antlr3

%files runtime -f .mfiles-antlr3-runtime
%license tool/LICENSE.txt

%files -n stringtemplate4 -f .mfiles-stringtemplate4
%doc ST4/README.md
%license ST4/LICENSE.txt

%files complete -f .mfiles-antlr3-complete
%license tool/LICENSE.txt gunit-LICENSE.txt ST4-LICENSE.txt ST3-LICENSE.txt antlr2-LICENSE.txt

%changelog
%autochangelog
