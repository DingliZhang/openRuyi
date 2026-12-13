# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           xerces-j2
Version:        2.12.2
Release:        %autorelease
Summary:        Apache Xerces XML parser for Java
License:        Apache-2.0 AND W3C
URL:            https://xerces.apache.org/xerces2-j/
#!RemoteAsset:  sha256:6dd1ebd4c88e935c182375346cd7365514bd8dd2ad2f30f0d0b05257bab34ee8
Source0:        https://archive.apache.org/dist/xerces/j/source/Xerces-J-src.%{version}.tar.gz
#!RemoteAsset:  sha256:b098c63df1a6cfea88cb5bf3c6bad902ed421faf7128e2f92083ba13517728d9
Source1:        https://maven.aliyun.com/repository/central/xerces/xercesImpl/%{version}/xercesImpl-%{version}.pom
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  mvn(xml-apis:xml-apis)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
Xerces provides Java implementations of XML parsers, XML Schema validation,
DOM, SAX and XML serialization.

%package samples
Summary:        Sample programs and XML documents for Xerces
Requires:       %{name} = %{version}-%{release}

%description samples
These examples demonstrate parsing and validating documents with Xerces.

%prep
%autosetup -n xerces-2_12_2
# Standard Ant supports the compiler attributes used by the old XJavac
# task. Use the distribution API and resolver instead of the tools archive.
sed -i -e '/<taskdef name="xjavac"/,/<\/taskdef>/d' \
       -e 's/<xjavac /<javac encoding="ISO-8859-1" /g' \
       -e '/<unzip src=".*src.apis.zip/,/<\/unzip>/d' \
       -e 's/:${tools.dir}\/${jar.serializer}//' build.xml
mkdir -p tools
ln -s "$(xmvn-resolve -c xml-apis:xml-apis)" tools/xml-apis.jar
ln -s "$(xmvn-resolve -c xml-resolver:xml-resolver)" tools/resolver.jar
sed -i 's/\r$//' LICENSE README NOTICE

%build
%ant -Djavac.source=8 -Djavac.target=8 -Dbuild.compiler=modern jar sampjar
%mvn_artifact %{SOURCE1} build/xercesImpl.jar

%install
%mvn_install
install -Dpm 0644 build/xercesSamples.jar %{buildroot}%{_datadir}/%{name}/xercesSamples.jar
cp -pr data %{buildroot}%{_datadir}/%{name}/

%check
java -cp build/xercesImpl.jar org.apache.xerces.impl.Version | grep -F 'Xerces-J %{version}'
jar tf build/xercesImpl.jar > contents
grep -Fx org/apache/xml/serialize/XMLSerializer.class contents
grep -Fx META-INF/services/javax.xml.parsers.DocumentBuilderFactory contents
echo '<root><item a="1">ok</item></root>' > sample.xml
java -cp build/xercesImpl.jar:build/xercesSamples.jar dom.Counter sample.xml | grep -F '2 elems, 1 attrs'

%files -f .mfiles
%doc README
%license LICENSE NOTICE LICENSE.DOM-software.html LICENSE.DOM-documentation.html LICENSE-SAX.html

%files samples
%{_datadir}/%{name}/


%changelog
%autochangelog
