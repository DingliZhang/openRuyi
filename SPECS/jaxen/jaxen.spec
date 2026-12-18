# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jdom_version 1.1.3
%global dom4j_version 2.1.4

# Build DOM, JDOM and dom4j adapters without the XOM and OSGi test stacks.
%bcond dom_only 1

Name:           jaxen
Version:        2.0.0
Release:        %autorelease
Summary:        XPath engine for Java object models
License:        BSD-3-Clause
URL:            https://github.com/jaxen-xpath/jaxen
VCS:            git:https://github.com/jaxen-xpath/jaxen.git
#!RemoteAsset:  sha256:e3a8e75ccc7d4c8bd07e36f52a0c18a199188710731bcf1a38c552de90ead14c
Source0:        https://github.com/jaxen-xpath/jaxen/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%if %{with dom_only}
#!RemoteAsset:  sha256:d03b383d96e8c3a0a3857f023683e413a4b1702a40fb1ef679d21d71e60d004b
Source1:        https://codeload.github.com/hunterhacker/jdom/tar.gz/refs/tags/jdom-%{jdom_version}#/jdom-jdom-%{jdom_version}.tar.gz
#!RemoteAsset:  sha256:a908e65bf3695cca03041fee27a62087ef5d3f07dce7690b724ae1e058da798e
Source2:        https://codeload.github.com/dom4j/dom4j/tar.gz/refs/tags/version-%{dom4j_version}#/dom4j-version-%{dom4j_version}.tar.gz
%endif
BuildArch:      noarch
BuildSystem:    maven

%if %{with dom_only}
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :jaxen
BuildOption(build):  -am
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8
%else
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.source=8
BuildOption(build):  -Dmaven.compiler.target=8
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
%if %{without dom_only}
BuildRequires:  mvn(dom4j:dom4j)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.jdom:jdom-legacy)
BuildRequires:  mvn(xom:xom)
%endif

%description
Jaxen evaluates XPath expressions over Java object models, including
W3C DOM, JDOM 1 and dom4j. JDOM 2 supplies its own adapter.

%prep
%if %{with dom_only}
%autosetup -a 1
tar -xf %{SOURCE2}
%else
%autosetup
%endif

# Distribution packages use the upstream release archive and Java tools.
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_xpath_set "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
sed -i 's/ -XX:MaxPermSize=256m//' pom.xml

%if %{with dom_only}
# Maven loads every reactor model before applying -pl. The OSGi test
# module requires the bundle lifecycle that the DOM stage cannot load.
%pom_disable_module integration-tests
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_xpath_set pom:project/pom:packaging jar core
%pom_remove_dep xom:xom core
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin core \
    '<configuration>
       <excludes>
         <exclude>org/jaxen/xom/**</exclude>
       </excludes>
       <testExcludes>
         <testExclude>**/XOM*.java</testExclude>
       </testExcludes>
     </configuration>'

# Both XPath implementations require these Jaxen adapters. Compile the
# upstream model sources for the tests and keep them out of the Jaxen JAR.
# The optional JAXB, datatype and pull readers belong to the dom4j build.
cp -a dom4j-version-%{dom4j_version}/src/main/java/org/dom4j core/src/java/main/org/
# dom4j 2 validates the local name. The Namespace already supplies the prefix.
sed -i 's/new DefaultAttribute("pre:foo",/new DefaultAttribute("foo",/g' \
    core/src/java/test/org/jaxen/test/DOM4JXPathTest.java
rm -r core/src/java/main/org/dom4j/{datatype,jaxb,xpp,io/XPPReader.java,io/XPP3Reader.java}
find jdom-jdom-%{jdom_version} -name '*.jar' -delete
cp -a jdom-jdom-%{jdom_version}/core/src/java/org/jdom core/src/java/main/org/
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration" \
    '<excludes><exclude>org/jdom/**</exclude><exclude>org/dom4j/**</exclude></excludes>' core
cp -p core/pom.xml core/pom-distribution.xml
%pom_remove_dep org.jdom:jdom-legacy core
%pom_remove_dep dom4j:dom4j core
%endif

install -Dpm 0644 LICENSE.txt core/src/main/resources/META-INF/LICENSE.txt

%if %{with dom_only}
%build -a
# Preserve the upstream optional JDOM and dom4j dependencies for installed clients.
cp -p core/pom-distribution.xml core/pom.xml
%endif

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
