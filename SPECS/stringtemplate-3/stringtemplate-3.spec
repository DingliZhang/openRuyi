# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           stringtemplate-3
Version:        3.2.1
Release:        %autorelease
Summary:        StringTemplate 3 template engine for Java
License:        BSD-3-Clause
URL:            https://www.stringtemplate.org/
VCS:            git:https://github.com/antlr/stringtemplate3.git
#!RemoteAsset:  sha256:3a0adbb7510c2822ca515c635e1ff1469b3ac78f6d2072e48478876b9191de20
Source0:        https://www.stringtemplate.org/download/stringtemplate-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(antlr:antlr)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
The StringTemplate 3 engine renders structured text from Java objects.
ANTLR 3 uses its org.antlr.stringtemplate API to render tree diagrams.

%prep
%autosetup -n stringtemplate-%{version}
# The source release also contains a development build and bundled jars.
rm -r target lib
grep -F 'String VERSION = "%{version}"' src/org/antlr/stringtemplate/StringTemplate.java
%pom_xpath_set pom:project/pom:version %{version}
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :antlr-maven-plugin
sed -i 's|<source>1.4</source>|<source>8</source>|; s|<target>1.4</target>|<target>8</target>|' pom.xml

# Generate all six grammars with the packaged tool in the upstream order.
pushd src/org/antlr/stringtemplate/language
for grammar in action template angle.bracket.template eval group interface; do
    antlr "$grammar.g"
done
popd

# Other tests install a process-wide group loader. Reset it for the
# no-loader case and make the reverse iteration order explicit for the
# two set fixtures that assert a specific rendering.
sed -i -e '/void testNoGroupLoader() throws Exception {/a\        StringTemplateGroup.registerGroupLoader(null);' \
    -e 's/Set s = new HashSet();/Set s = new java.util.TreeSet(java.util.Collections.reverseOrder());/' \
    test/org/antlr/stringtemplate/test/TestStringTemplate.java

%files -f .mfiles
%doc CHANGES.txt README.txt
%license LICENSE.txt

%changelog
%autochangelog
