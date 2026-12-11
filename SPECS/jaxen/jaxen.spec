# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The DOM-only stage supplies Jaxen to the libraries implementing its adapters.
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
BuildArch:      noarch
BuildSystem:    maven

%if %{with dom_only}
BuildOption(build):  -j -- -pl :jaxen -am -Dmaven.compiler.source=8 -Dmaven.compiler.target=8
%else
BuildOption(build):  -j -- -Dmaven.compiler.source=8 -Dmaven.compiler.target=8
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
W3C DOM and the JDOM 2 adapter supplied by JDOM.

%prep
%autosetup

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
%pom_remove_dep dom4j:dom4j core
%pom_remove_dep org.jdom:jdom-legacy core
%pom_remove_dep xom:xom core
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin core \
    '<configuration><excludes><exclude>org/jaxen/dom4j/**</exclude><exclude>org/jaxen/jdom/**</exclude><exclude>org/jaxen/xom/**</exclude></excludes><testExcludes><testExclude>**/DOM4J*.java</testExclude><testExclude>**/JDOM*.java</testExclude><testExclude>**/XOM*.java</testExclude></testExcludes></configuration>'
%endif

install -Dpm 0644 LICENSE.txt core/src/main/resources/META-INF/LICENSE.txt

%check
jar tf core/target/%{name}-%{version}.jar > core/target/jar-contents
grep -Fx 'org/jaxen/dom/DOMXPath.class' core/target/jar-contents
test -n "$(find core/target/surefire-reports -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
