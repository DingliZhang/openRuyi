# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdom2
Version:        2.0.6.1
Release:        %autorelease
Summary:        Java object model for XML documents
License:        Saxpath
URL:            https://www.jdom.org/
VCS:            git:https://github.com/hunterhacker/jdom.git
#!RemoteAsset:  sha256:18639399104d5c57b92fd6791823a74393651e80499b67ae3067294d62df083e
Source0:        https://github.com/hunterhacker/jdom/archive/refs/tags/JDOM-%{version}.tar.gz#/jdom2-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(xerces:xercesImpl)
Requires:       mvn(jaxen:jaxen)

%description
JDOM 2 provides the org.jdom2 API for reading, editing, and writing XML
with SAX, DOM, StAX, and Jaxen XPath support.

%prep
%autosetup -n jdom-JDOM-%{version}
find . -name '*.jar' -delete

sed -i 's/\r$//' LICENSE.txt CHANGES.txt

# Expand the POM template used by the upstream Ant Maven publication target.
sed -e 's/@artifactID@/jdom2/g' -e 's/@version@/%{version}/g' -e 's/@jdk@/8/g' \
    -e '/^@license@$/r LICENSE.txt' -e '/^@license@$/d' maven/maven.pom > pom.xml

%pom_xpath_inject pom:project '<build>
  <sourceDirectory>core/src/java</sourceDirectory>
</build>'
%pom_remove_dep xalan:xalan
%pom_add_plugin :maven-jar-plugin . '
  <configuration><archive><manifestEntries>
    <Automatic-Module-Name>org.jdom2</Automatic-Module-Name>
    <Implementation-Version>${project.version}</Implementation-Version>
  </manifestEntries></archive></configuration>'

install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
sed -i 's/\r$//' README.md

%files -f .mfiles
%doc CHANGES.txt README.md
%license LICENSE.txt

%changelog
%autochangelog
