# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xalan-j2
Version:        2.7.3
Release:        %autorelease
Summary:        Apache XSLT processor and XPath implementation
License:        Apache-2.0 AND W3C
URL:            https://xalan.apache.org/xalan-j/
VCS:            git:https://github.com/apache/xalan-java.git
#!RemoteAsset:  sha256:638453194b6eb68f07f8d6becb14ff849913d3e93991fb866994badb94556456
Source0:        https://archive.apache.org/dist/xalan/xalan-j/source/xalan-j_2_7_3-src.tar.gz
#!RemoteAsset:  sha256:9358b7b07f59b9e1801fd8761cc4801456a9baca29d2f204f0561cef490f1822
Source1:        https://maven.aliyun.com/repository/central/xalan/xalan/%{version}/xalan-%{version}.pom
#!RemoteAsset:  sha256:cd6427fae77a1cd4b2afdbae43f54b4fb04d18b4517148aff398fd777a54f8d3
Source2:        https://maven.aliyun.com/repository/central/xalan/serializer/%{version}/serializer-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Adapt the XPath lexer to the system JFlex generator.
Patch0:         2000-xalan-jflex.patch
# Give the XSLTC compilation checks a separate Ant target.
Patch1:         2001-xalan-test-target.patch

BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.jtidy:jtidy)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(de.jflex:cup)
BuildRequires:  mvn(de.jflex:cup_runtime)
BuildRequires:  mvn(de.jflex:jflex)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.bcel:bcel)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(xerces:xercesImpl)
BuildRequires:  mvn(xml-apis:xml-apis)

%description
Apache Xalan implements XSLT 1.0 and XPath 1.0. It includes the interpretive
processor, the XSLTC compiler and runtime, and the XML serializer.

%prep
%autosetup -N -n xalan-j_2_7_3
# Use trailing context in the grammar in place of JLex buffer internals.
sed -i 's/[[:space:]]*$//' src/org/apache/xalan/xsltc/compiler/xpath.{cup,lex} xalan-test/build.xml
%autopatch -p1
find . -type f \( -name '*.jar' -o -name '*.class' \) -delete
sed -i '/<bootclasspath/d' build.xml
sed -i '/^Class-Path:/d' src/MANIFEST.MF src/MANIFEST.SERIALIZER
sed -i 's/\r$//' LICENSE.txt NOTICE.txt README

# The published POMs omit dependencies that the binary distribution bundles.
install -pm 0644 %{SOURCE1} pom.xml
install -pm 0644 %{SOURCE2} serializer.pom
%pom_add_dep 'xalan:serializer:${project.version}'
%pom_add_dep de.jflex:cup_runtime
%pom_add_dep org.apache.bcel:bcel
%pom_add_dep xerces:xercesImpl
%pom_add_dep xml-apis:xml-apis serializer.pom

%build
# Regenerate the XPath parser and scanner from the release grammars.
(
    cd src/org/apache/xalan/xsltc/compiler
    rm XPathParser.java XPathLexer.java sym.java
    java -cp "$(xmvn-resolve de.jflex:cup):$(xmvn-resolve de.jflex:cup_runtime)" \
        java_cup.Main -parser XPathParser -expect 0 < xpath.cup
    jflex xpath.lex
)

%ant -Dcompiler.source=1.8 -Dcompiler.target=1.8 -Djava.awt.headless=true \
    -Dxmlapis.jar="$(xmvn-resolve xml-apis:xml-apis)" \
    -Dparser.jar="$(xmvn-resolve xerces:xercesImpl)" \
    -Dbcel.jar="$(xmvn-resolve org.apache.bcel:bcel)" \
    -Druntime.jar="$(xmvn-resolve de.jflex:cup_runtime)" \
    -Djava_cup.jar="$(xmvn-resolve de.jflex:cup)" unbundledjar

%mvn_artifact pom.xml build/xalan-unbundled.jar
%mvn_artifact serializer.pom build/serializer.jar

%check
# Ant loads the test tasks before execution. Rebuild them before invoking
# the upstream XSLTC compilation tests on the application class path.
xalan="$PWD/build/xalan-unbundled.jar"
serializer="$PWD/build/serializer.jar"
compiler="$(xmvn-resolve org.apache.bcel:bcel):$(xmvn-resolve de.jflex:cup_runtime)"
commons="$(xmvn-resolve commons-io:commons-io):$(xmvn-resolve org.apache.commons:commons-lang3)"
cd xalan-test
mkdir -p java/build
javac --release 8 -d java/build -sourcepath java/src \
    -cp "$(xmvn-resolve org.apache.ant:ant):$(xmvn-resolve com.github.jtidy:jtidy):$xalan:$serializer" \
    java/src/org/apache/qetest/xsl/{XSLTestAntTask,XSLApiTestsResultTask,XsltcTestsTask}.java
%ant -Dxalan.jar="$xalan" -Dser.jar="$serializer" \
    -Dxml-apis.jar="$(xmvn-resolve xml-apis:xml-apis)" \
    -Dparserjar="$(xmvn-resolve xerces:xercesImpl)" \
    -Djtidy.jar="$(xmvn-resolve com.github.jtidy:jtidy)" \
    -Dant.build.javac.source=8 -Dant.build.javac.target=8 jar
%ant -lib "$xalan:$serializer:$compiler:$commons" verify.xsltc.compilation

%files -f .mfiles
%doc README
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
