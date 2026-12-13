# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           msv
Version:        2022.7
Release:        %autorelease
Summary:        Multi-Schema Validator and XML Schema datatypes
License:        Apache-1.1 AND BSD-3-Clause AND BSD-3-Clause-Sun
URL:            https://xmlark.github.io/msv/
VCS:            git:https://github.com/xmlark/msv.git
#!RemoteAsset:  sha256:8b1279458c32580f17116bcd0af87ec583279bfa00276248f180118cdc823e3e
Source0:        https://codeload.github.com/xmlark/msv/tar.gz/refs/tags/msv-%{version}#/msv-msv-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.relaxng:relaxngDatatype)
BuildRequires:  mvn(isorelax:isorelax)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:flatten-maven-plugin)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(xerces:xercesImpl)
BuildRequires:  mvn(xml-apis:xml-apis)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
MSV validates XML documents against RELAX NG, RELAX Namespace, RELAX Core,
TREX, XML DTDs and XML Schema grammars. It includes an XML Schema datatype
library and a tool for converting schemas to RELAX NG.

%prep
%autosetup -n msv-msv-%{version}
%pom_xpath_remove 'pom:project/pom:modules/pom:module[not(.="msv" or .="xsdlib" or .="rngconverter")]'
%pom_xpath_remove 'pom:build/pom:extensions'
%pom_remove_dep org.apache.maven.scm:maven-scm-provider-gitexe
%pom_change_dep -r relaxngDatatype:relaxngDatatype com.github.relaxng:relaxngDatatype:any
%pom_remove_plugin -r :maven-javadoc-plugin
# Woodstox uses the public grammar APIs and com.sun.msv.util.StartTagInfo.
%pom_xpath_remove pom:instructions/pom:Private-Package msv
sed -i '/com.sun.msv.scanner\*,/a\                                    com.sun.msv.util,' msv/pom.xml
# Use system libraries instead of embedding them in standalone distributions.
%pom_remove_plugin :maven-assembly-plugin msv xsdlib rngconverter
# Run the upstream manifest test against the jar we ship.
sed -i -e 's/-jar-with-dependencies.jar/.jar/' \
    -e 's/"-jar", jarPath,/"-cp", jarPath + File.pathSeparator + System.getProperty("surefire.test.class.path"), Driver.class.getName(),/' \
    -e 's/"java -jar"/"java -cp "/' \
    msv/src/test/java/com/sun/msv/integrationtest/JarManifestIT.java
# The converter tests use the validator's test fixtures.
%pom_xpath_inject 'pom:execution[pom:goals/pom:goal="test-jar"]' '<configuration><archive combine.self="override"/></configuration>' msv xsdlib
# Point the verifier and converter suites at the XSD shipped with MSV.
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
  <systemPropertyVariables>
    <XSDBatchTestDir>${project.basedir}/../rngconverter/src/test/resources/testcases</XSDBatchTestDir>
  </systemPropertyVariables>' msv rngconverter
%mvn_package ':*:jar:tests:' __noinstall

%files -f .mfiles
%doc README.md
%license docs/core/Apache-LICENSE-1.1.txt docs/core/license.txt

%changelog
%autochangelog
