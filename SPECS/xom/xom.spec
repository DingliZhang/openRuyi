# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           xom
Version:        1.4.6
Release:        %autorelease
Summary:        Java API for streaming and tree-based XML processing
License:        LGPL-2.1-only
URL:            https://xom.nu/
VCS:            git:https://github.com/elharo/xom.git
#!RemoteAsset:  sha256:5b7b22613f73b728bcd2e7a78c48d426d94cbfd40d094f1bca434a857fd9c86e
Source0:        https://codeload.github.com/elharo/xom/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(xerces:xercesImpl)

%description
XOM reads, creates and serializes XML documents. Its tree and streaming
APIs include namespace handling, XPath queries and canonicalization.

%prep
%autosetup
# Use the distribution's XPath engine in place of the bundled Jaxen sources.
# XPathTest loads the upstream integration fixtures from this directory.
unzip -q jaxen-*-core-src.zip '*/core/src/xml/*' -d build
rm jaxen-*-core-src.zip
sed 's/@VERSION@/%{version}/g' project.xml > pom.xml
%pom_add_dep jaxen:jaxen
%pom_add_dep junit:junit '<optional>true</optional>'
printf '%%s' '%{version}' > src/nu/xom/version.txt
mkdir -p src/test/java/nu/xom
mv src/nu/xom/tests src/test/java/nu/xom/
mkdir src/nu/xom/tests
mv src/test/java/nu/xom/tests/XOMTestCase.java src/nu/xom/tests/
%pom_xpath_inject pom:project/pom:build '
  <resources>
    <resource>
      <directory>src</directory>
      <includes>
        <include>nu/xom/*.dat</include>
        <include>nu/xom/version.txt</include>
      </includes>
    </resource>
  </resources>'
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin '
  <configuration>
    <includes>
      <include>nu/xom/*.java</include>
      <include>nu/xom/canonical/*.java</include>
      <include>nu/xom/converters/*.java</include>
      <include>nu/xom/xinclude/*.java</include>
      <include>nu/xom/xslt/*.java</include>
      <include>nu/xom/tests/XOMTestCase.java</include>
    </includes>
  </configuration>'
# Use the same test selection as the upstream Ant test target.
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin '
  <configuration>
    <!-- AttributesTest checks the message on repeated bounds exceptions. -->
    <argLine>-XX:-OmitStackTraceInFastThrow</argLine>
    <environmentVariables><CI>true</CI></environmentVariables>
    <includes><include>**/*Test.java</include></includes>
    <excludes>
      <exclude>**/MegaTest.java</exclude>
      <exclude>**/EBCDICTest.java</exclude>
    </excludes>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt lgpl.txt

%changelog
%autochangelog
