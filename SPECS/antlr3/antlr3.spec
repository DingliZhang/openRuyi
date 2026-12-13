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
# Only the generated Java files from the matching source releases
# are needed to build a temporary grammar generator.
#!RemoteAsset:  sha256:e55877af65378d843f2dfc289ff2f18840e2cf648246332b25704f77d4df7ab0
Source2:        https://maven.aliyun.com/repository/central/org/antlr/antlr/%{antlr_version}/antlr-%{antlr_version}-sources.jar
#!RemoteAsset:  sha256:64904f5a5f451c0691abbd20aba8d703df11f9a04ab4e702b8d0ea10d3cf31fc
Source3:        https://maven.aliyun.com/repository/central/org/antlr/ST4/%{st_version}/ST4-%{st_version}-sources.jar
# Include the corresponding sources and licenses for the two libraries
# embedded in the full shaded archive.
#!RemoteAsset:  sha256:853aeb021aef7586bda29e74a6b03006bcb565a755c86b66032d8ec31b67dbb9
Source4:        https://www.antlr2.org/download/antlr-2.7.7.tar.gz
#!RemoteAsset:  sha256:3a0adbb7510c2822ca515c635e1ff1469b3ac78f6d2072e48478876b9191de20
Source5:        https://www.stringtemplate.org/download/stringtemplate-3.2.1.tar.gz
# Match the diagnostic to the grammar input regardless of set iteration order.
Patch2000:      2000-order-independent-dfa-test.patch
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
BuildRequires:  unzip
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

# The shade plugin cannot retrieve source classifiers for system
# dependencies offline. Populate its two source archives from the same
# release trees used for the installed libraries.
mkdir embedded
tar -xf %{SOURCE4} -C embedded antlr-2.7.7/antlr antlr-2.7.7/LICENSE.txt
tar -xf %{SOURCE5} -C embedded stringtemplate-3.2.1/src stringtemplate-3.2.1/LICENSE.txt
pushd embedded/stringtemplate-3.2.1/src/org/antlr/stringtemplate/language
for grammar in action template angle.bracket.template eval group interface; do
    antlr "$grammar.g"
done
popd
cp -p gunit/LICENSE.txt gunit-LICENSE.txt
cp -p ST4/LICENSE.txt ST4-LICENSE.txt
cp -p embedded/antlr-2.7.7/LICENSE.txt antlr2-LICENSE.txt
cp -p embedded/stringtemplate-3.2.1/LICENSE.txt ST3-LICENSE.txt

%mvn_file :ST4 stringtemplate4/ST4
%mvn_package :antlr-master antlr3-runtime
%mvn_package :antlr-runtime antlr3-runtime
%mvn_package :ST4 stringtemplate4
%mvn_package :antlr-complete antlr3-complete
%mvn_package :antlr-complete:jar:no-st3 antlr3-complete

%build -p
mkdir -p seed/src seed/classes
unzip -q %{SOURCE2} 'org/antlr/grammar/v3/*.java' -d seed/src
unzip -q %{SOURCE3} 'org/stringtemplate/v4/compiler/GroupLexer.java' \
    'org/stringtemplate/v4/compiler/GroupParser.java' \
    'org/stringtemplate/v4/compiler/STParser.java' \
    'org/stringtemplate/v4/compiler/CodeGenerator.java' -d seed/src
find seed/src runtime/Java/src/main/java tool/src/main/java ST4/src -name '*.java' | sort > seed/sources
cp=$(build-classpath antlr stringtemplate/stringtemplate)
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

%build -a
archive=antlr-complete/target/antlr-complete-%{antlr_version}
mkdir sources
for dir in runtime/Java/src/main/java tool/src/main/java ST4/src gunit/src/main/java gunit/target/generated-sources/antlr3; do
    cp -a "$dir"/org sources/
done
jar --create --file "$archive-no-st3-sources.jar" -C sources .
cp -a embedded/antlr-2.7.7/antlr sources/
cp -a embedded/stringtemplate-3.2.1/src/org sources/
jar --create --file "$archive-sources.jar" -C sources .

%install -a
%jpackage_script org.antlr.Tool "" "" antlr3/antlr:antlr3/antlr-runtime:stringtemplate4/ST4:stringtemplate/stringtemplate:antlr antlr3

%check
unzip -p gunit-maven-plugin/target/maven-gunit-plugin-%{antlr_version}.jar META-INF/maven/plugin.xml | grep -F '<goal>gunit</goal>'
unzip -p antlr3-maven-plugin/target/antlr3-maven-plugin-%{antlr_version}.jar META-INF/maven/plugin.xml | grep -F '<goal>antlr</goal>'
unzip -p antlr3-maven-archetype/target/antlr3-maven-archetype-%{antlr_version}.jar META-INF/maven/archetype-metadata.xml | grep -F archetype-descriptor
for f in antlr-complete/target/antlr-complete-%{antlr_version}{,-no-st3}.jar; do
    jar tf "${f%.jar}-sources.jar" > sources.list
    grep -Fx org/antlr/Tool.java sources.list
    grep -Fx org/stringtemplate/v4/ST.java sources.list
    java -jar "$f" -version 2>&1 | grep -F '%{antlr_version}'
done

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
