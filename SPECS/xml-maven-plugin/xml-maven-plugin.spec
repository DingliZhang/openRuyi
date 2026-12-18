# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           xml-maven-plugin
Version:        1.2.2
Release:        %autorelease
Summary:        Maven plugin for XML validation and transformation
License:        Apache-2.0
URL:            https://www.mojohaus.org/xml-maven-plugin/
VCS:            git:https://github.com/mojohaus/xml-maven-plugin.git
#!RemoteAsset:  sha256:fec3a31f2300abcaae693ede162a7181b0367e850d7c50aec71fc1e2b9e8c373
Source0:        https://codeload.github.com/mojohaus/xml-maven-plugin/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:0ed94db44402526e7a683424d0bd4b65e5bc50e65d9b9a762b11b30bae06d0c8
Source1:        https://www.w3.org/2001/03/xml.xsd#/xml-200103.xsd
#!RemoteAsset:  sha256:2032ead9fd47a61b22fe56aa02be1840bd9bb9015b0c0d3f1e8aac75dd91c3b9
Source2:        https://www.w3.org/2001/XMLSchema.dtd
#!RemoteAsset:  sha256:6946432ca7af2e9584f91b48564111fd2c73c8debbbcd9a0e3f5ddd382eeb51c
Source3:        https://www.w3.org/2001/datatypes.dtd
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.componentcorp.xml.validation:jxvc)
BuildRequires:  mvn(com.componentcorp.xml.validation:relaxng-compact)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.sf.saxon:Saxon-HE)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-testing:maven-plugin-testing-harness)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:mojo-parent:pom:)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-resources)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:  mvn(xalan:serializer)
BuildRequires:  mvn(xalan:xalan)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
This plugin validates XML documents against schemas, transforms them with
XSLT stylesheets and resolves external resources through XML catalogs.

%prep
%autosetup -n %{name}-%{name}-%{version}

# Keep the parent formatter out of the packaging build.
%pom_add_plugin com.diffplug.spotless:spotless-maven-plugin . '
  <executions><execution><id>spotless-check</id><phase>none</phase></execution></executions>'

# Recreate the upstream classpath catalog from its XML sources.
fixture=src/test/multimodule/xsd-import
rm "$fixture"/validation/*.jar
jar cf "$fixture"/validation/xsd-classpath-catalog-0.1.jar \
    -C "$fixture"/catalog/src/main/resources catalogue.xml \
    -C src/test/it12 xsd/messages.xsd -C src/test/it12 xsd/simpletypes.xsd

# Keep the XInclude test offline while retaining xml:base validation.
cp -p %{SOURCE1} src/test/xinclude-xsd/xsd/xml.xsd
cp -p %{SOURCE2} %{SOURCE3} src/test/xinclude-xsd/xsd/
sed -i 's|http://www.w3.org/2001/03/xml.xsd|xml.xsd|' src/test/xinclude-xsd/xsd/schema.xsd

# Exercise the installed Saxon HE processor in the upstream vendor test.
%pom_add_dep net.sf.saxon:Saxon-HE::test
sed -i 's|<xsl:stylesheet xmlns:xsl=|<xsl:stylesheet version="3.0" xmlns:xsl=|' src/test/it8/it8.xsl
sed -i -e 's/SAXON 8.7 from Saxonica/Saxonica/' \
    -e 's|assertEquals("2.0", eval(doc1, "/root/version"))|assertEquals("3.0", eval(doc1, "/root/version"))|' \
    src/test/java/org/codehaus/mojo/xml/test/TransformMojoTest.java

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
