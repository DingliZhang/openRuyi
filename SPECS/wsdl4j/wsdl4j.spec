# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           wsdl4j
Version:        1.6.3
Release:        %autorelease
Summary:        Java library for reading and writing WSDL documents
License:        CPL-1.0
URL:            https://sourceforge.net/projects/wsdl4j/
# VCS: No VCS link available
#!RemoteAsset:  sha256:a664b528fa91e83c6bf983fe8da13e3f5b6c0d894b15f21186aa30b63842fa14
Source0:        https://deb.debian.org/debian/pool/main/w/wsdl4j/wsdl4j_%{version}.orig.tar.gz
#!RemoteAsset:  sha256:a90432e8b71cf30292355c8c1221c47e13f2721534823cc645e2ddced4dd7d28
Source1:        https://maven.aliyun.com/repository/central/wsdl4j/wsdl4j/%{version}/wsdl4j-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
WSDL4J implements the Java APIs for WSDL. It reads, creates, manipulates
and writes service definitions, bindings and extension elements.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
# The upstream build puts QName in a separate jar for pre-JAXP JDKs.
mkdir -p src/main/java/javax
mv src/javax/wsdl src/main/java/javax/
mv src/com src/main/java/
%pom_xpath_set pom:project/pom:packaging bundle
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Bundle-SymbolicName>javax.wsdl</Bundle-SymbolicName>
      <Export-Package>javax.wsdl.*,com.ibm.wsdl.*</Export-Package>
      <Specification-Title>JWSDL</Specification-Title>
      <Specification-Version>1.2</Specification-Version>
      <Specification-Vendor>IBM (Java Community Process)</Specification-Vendor>
      <Implementation-Title>WSDL4J</Implementation-Title>
      <Implementation-Version>%{version}</Implementation-Version>
      <Implementation-Vendor>IBM</Implementation-Vendor>
    </instructions>
  </configuration>'

%files -f .mfiles
%license license.html

%changelog
%autochangelog
