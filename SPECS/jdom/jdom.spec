# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jdom2_version 2.0.6.1
%bcond_with all_parser_tests
%bcond_with stax_roundtrip_failures

Name:           jdom
Version:        1.1.3
Release:        %autorelease
Summary:        JDOM 1 Java XML document model
License:        Saxpath
URL:            https://www.jdom.org/
VCS:            git:https://github.com/hunterhacker/jdom.git
#!RemoteAsset:  sha256:d03b383d96e8c3a0a3857f023683e413a4b1702a40fb1ef679d21d71e60d004b
Source0:        https://codeload.github.com/hunterhacker/jdom/tar.gz/refs/tags/jdom-%{version}#/jdom-jdom-%{version}.tar.gz
#!RemoteAsset:  sha256:18639399104d5c57b92fd6791823a74393651e80499b67ae3067294d62df083e
Source1:        https://github.com/hunterhacker/jdom/archive/refs/tags/JDOM-%{jdom2_version}.tar.gz#/jdom2-%{jdom2_version}.tar.gz
# Backport JDOM's SAX configuration handling from openSUSE.
# https://github.com/hunterhacker/jdom/pull/188
Patch1000:      1000-use-upstream-sax-feature-mapping.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
# Xalan needs BCEL, whose test dependencies include Byte Buddy built
# with the Shade plugin. Shade needs JDOM 2 itself.
%if %{with all_parser_tests}
BuildRequires:  mvn(xalan:xalan)
%endif
BuildRequires:  mvn(xerces:xercesImpl)
Requires:       mvn(jaxen:jaxen)

%description
JDOM 1 supplies an in-memory Java XML model, SAX and DOM conversion,
XML writing, and XPath queries.

%global jdom_version %{version}

%package -n jdom2
Version:        %{jdom2_version}
Summary:        Java object model for XML documents
Requires:       mvn(jaxen:jaxen)

%description -n jdom2
JDOM 2 provides the org.jdom2 API for reading, editing, and writing XML
with SAX, DOM, StAX, and Jaxen XPath support.

%prep
%autosetup -c -a 1 -N
mv jdom-jdom-%{jdom_version} jdom1
mv jdom-JDOM-%{jdom2_version} jdom2
%patch -P 1000 -p1 -d jdom1
find . -name '*.jar' -delete

cat > pom.xml <<'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.jdom</groupId>
  <artifactId>jdom-build</artifactId>
  <version>%{jdom_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>jdom1</module>
    <module>jdom2</module>
  </modules>
</project>
EOF

# Surefire uses the declared JUnit version to select its provider.
junit_ver=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(junit:junit)')
pushd jdom1
# Expand the same POM template as the upstream release build.
sed -e 's/@artifactID@/jdom/' -e 's/@version@/%{jdom_version}/' -e 's/@jdk@/1.2/' \
    maven.pom > pom.xml
%pom_add_dep "junit:junit:$junit_ver:test"
%pom_xpath_inject pom:properties '<project.build.sourceEncoding>ISO-8859-1</project.build.sourceEncoding>'
%pom_xpath_inject pom:project '<build>
  <sourceDirectory>core/src/java</sourceDirectory>
  <testSourceDirectory>test/src/java</testSourceDirectory>
</build>'
# JUnit 4 retains JUnit 3's console runner, but no longer ships Swing UI.
sed -i 's/junit.swingui.TestRunner/junit.textui.TestRunner/' \
    test/src/java/org/jdom/test/cases/Alltests.java
install -Dpm 0644 test/src/java/org/jdom/test/Test.properties src/test/resources/org/jdom/test/Test.properties
ln -s test/resources resources
install -Dpm 0644 core/LICENSE.txt src/main/resources/META-INF/LICENSE.txt
popd

pushd jdom2
sed -i 's/\r$//' LICENSE.txt CHANGES.txt

# Expand the POM template used by the upstream Ant Maven publication target.
sed -e 's/@artifactID@/jdom2/g' -e 's/@version@/%{jdom2_version}/g' -e 's/@jdk@/8/g' \
    -e '/^@license@$/r LICENSE.txt' -e '/^@license@$/d' maven/maven.pom > pom.xml
%pom_add_dep "junit:junit:$junit_ver:test"

# TestJavaCompiled and TestXalanCompiled use the contrib XPath adapters.
# The unrelated schema adapter would introduce a cycle through ISO RELAX.
install -d test/src/java/org/jdom2/contrib
cp -a contrib/src/java/org/jdom2/contrib/dom test/src/java/org/jdom2/contrib/
install -d test/src/java/org/jdom2/contrib/xpath
cp -a contrib/src/java/org/jdom2/contrib/xpath/java test/src/java/org/jdom2/contrib/xpath/

# The upstream compile.junit target also copies non-Java test fixtures.
%pom_xpath_inject pom:project '<build>
  <sourceDirectory>core/src/java</sourceDirectory>
  <testSourceDirectory>test/src/java</testSourceDirectory>
  <testResources>
    <testResource><directory>test/src/resources</directory></testResource>
    <testResource>
      <directory>test/src/java</directory>
      <excludes><exclude>**/*.java</exclude></excludes>
    </testResource>
  </testResources>
</build>'
%if %{with all_parser_tests}
cp -a contrib/src/java/org/jdom2/contrib/xpath/xalan test/src/java/org/jdom2/contrib/xpath/
%else
%pom_remove_dep xalan:xalan
%pom_add_plugin :maven-compiler-plugin . '
  <configuration><testExcludes><testExclude>**/TestXalanCompiled.java</testExclude></testExcludes></configuration>'
%endif
%pom_add_plugin :maven-jar-plugin . '
  <configuration><archive><manifestEntries>
    <Automatic-Module-Name>org.jdom2</Automatic-Module-Name>
    <Implementation-Version>${project.version}</Implementation-Version>
  </manifestEntries></archive></configuration>'

# The JDK StAX writer encodes each supplementary character as a single XML
# character reference.
sed -i 's|&#xd800;&#xdc00;|\&#x10000;|g' \
    test/src/java/org/jdom2/test/cases/output/TestStAX{Event,Stream}Outputter.java

echo '**/generate/**' > test-excludes
%if %{without stax_roundtrip_failures}
# TestStAXReader2Writer documents these JDK identity transformer limitations.
# It loses comments and incorrectly resets the default namespace.
echo 'org.jdom2.test.cases.output.TestStAXReader2Writer#testComplex' >> test-excludes
echo 'org.jdom2.test.cases.output.TestStAXReader2Writer#testNamespaces' >> test-excludes
%endif
%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <includes><include>**/Test*.java</include></includes>
    <excludesFile>${project.basedir}/test-excludes</excludesFile>
  </configuration>'
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
popd

%mvn_package :jdom-build __noinstall
%mvn_alias org.jdom:jdom jdom:jdom org.jdom:jdom-legacy
%mvn_package org.jdom:jdom2 jdom2
%mvn_file org.jdom:jdom2 jdom2/jdom2

sed -i 's/\r$//' jdom2/README.md

%files -f .mfiles
%doc jdom1/core/CHANGES.txt jdom1/core/README.txt
%license jdom1/core/LICENSE.txt

%files -n jdom2 -f .mfiles-jdom2
%doc jdom2/CHANGES.txt jdom2/README.md
%license jdom2/LICENSE.txt

%changelog
%autochangelog
