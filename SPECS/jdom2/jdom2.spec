# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond all_parser_tests 0

Name:           jdom2
Version:        2.0.6.1
Release:        %autorelease
Summary:        Java object model for XML documents
License:        Saxpath
URL:            https://www.jdom.org/
VCS:            git:https://github.com/hunterhacker/jdom.git
#!RemoteAsset:  sha256:18639399104d5c57b92fd6791823a74393651e80499b67ae3067294d62df083e
Source0:        https://github.com/hunterhacker/jdom/archive/refs/tags/JDOM-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
%if %{with all_parser_tests}
BuildRequires:  mvn(xalan:xalan)
BuildRequires:  mvn(xerces:xercesImpl)
%endif

Requires:       mvn(jaxen:jaxen)

%description
JDOM 2 provides an object model for reading, editing, and writing XML in
Java. It integrates with SAX, DOM, StAX, and the Jaxen XPath engine.

%prep
%autosetup -n jdom-JDOM-%{version}
sed -i 's/\r$//' LICENSE.txt CHANGES.txt

# Expand the POM template used by the upstream Ant Maven publication target.
sed -e 's/@artifactID@/jdom2/g' -e 's/@version@/%{version}/g' -e 's/@jdk@/8/g' \
    -e '/^@license@$/r LICENSE.txt' -e '/^@license@$/d' maven/maven.pom > pom.xml
%pom_change_dep jaxen:jaxen jaxen:jaxen:2.0.0
%pom_add_dep junit:junit:4.13.2:test
%pom_xpath_inject pom:project \
    '<build><sourceDirectory>core/src/java</sourceDirectory><testSourceDirectory>test/src/java</testSourceDirectory><testResources><testResource><directory>test/src/resources</directory></testResource></testResources></build>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestEntries><Automatic-Module-Name>org.jdom2</Automatic-Module-Name><Implementation-Version>%{version}</Implementation-Version></manifestEntries></archive></configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin . \
    '<configuration><includes><include>**/Test*.java</include></includes><excludes><exclude>**/generate/**</exclude></excludes></configuration>'

%if %{with all_parser_tests}
# The upstream test target compiles the optional contrib XPath adapters.
cp -a contrib/src/java/. test/src/java/
%else
# The first release uses the Jaxen XPath tests while the optional parsers
# and their test fixtures are being packaged.
%pom_remove_dep xalan:xalan
%pom_remove_dep xerces:xercesImpl
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin . \
    '<configuration><testIncludes><testInclude>**/xpath/*.java</testInclude></testIncludes><testExcludes><testExclude>**/TestXalanCompiled.java</testExclude><testExclude>**/TestJavaCompiled.java</testExclude></testExcludes></configuration>'
%endif
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt

%check
jar tf target/%{name}-%{version}.jar > target/jar-contents
grep -Fx 'org/jdom2/xpath/jaxen/JaxenXPathFactory.class' target/jar-contents
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc CHANGES.txt README.md
%license LICENSE.txt

%changelog
%autochangelog
