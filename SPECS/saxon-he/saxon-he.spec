# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global commit 45924081b69cabf8e55baafcfb1833f7c544b823
%bcond axiom 0

Name:           saxon-he
Version:        13.1
Release:        %autorelease
Summary:        Saxon Home Edition XSLT, XPath and XQuery processor
License:        MPL-2.0
URL:            https://www.saxonica.com/
VCS:            git:https://github.com/Saxonica/Saxon-HE.git
#!RemoteAsset:  sha256:2c9ff507ec9ec8b7864d3e0cdb6d60eb5d48bd7aa772153b0594063b744bc00d
Source0:        https://raw.githubusercontent.com/Saxonica/Saxon-HE/%{commit}/13/source/saxon13-1source.zip
#!RemoteAsset:  sha256:18d5e5ae1489b4625babf0ad24578491f0ec672e53c1023f50e8724065745fc1
Source1:        https://maven.aliyun.com/repository/central/net/sf/saxon/Saxon-HE/%{version}/Saxon-HE-%{version}.pom
#!RemoteAsset:  sha256:fab3dd6bdab226f1c08630b1dd917e11fcb4ec5e1e020e2c16f83a0a13863e85
Source2:        https://www.mozilla.org/media/MPL/2.0/index.815ca599c9df.txt#/MPL-2.0.txt
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(org.dom4j:dom4j)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(org.xmlresolver:xmlresolver)
BuildRequires:  mvn(org.xmlresolver:xmlresolver::data:)
BuildRequires:  mvn(xom:xom)
%if %{with axiom}
BuildRequires:  mvn(org.apache.ws.commons.axiom:axiom-api)
%endif

%description
Saxon Home Edition provides an XSLT processor, an XPath engine and an
XQuery implementation. It includes command line tools and Java APIs for
transforming and querying XML documents.

%prep
%autosetup -c
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} MPL-2.0.txt
# These adapters ship in the HE source archive and are optional at runtime.
%pom_add_dep org.dom4j:dom4j '<optional>true</optional>'
%pom_add_dep org.jdom:jdom2 '<optional>true</optional>'
%pom_add_dep xom:xom '<optional>true</optional>'
%if %{with axiom}
%pom_add_dep org.apache.ws.commons.axiom:axiom-api '<optional>true</optional>'
%endif

%build
# The optional HTML parser in the published POM is not used by the Java sources.
cp=$(xmvn-resolve -c org.xmlresolver:xmlresolver jline:jline org.dom4j:dom4j org.jdom:jdom2 xom:xom)
%if %{with axiom}
cp="$cp:$(xmvn-resolve org.apache.ws.commons.axiom:axiom-api)"
%else
rm -r net/sf/saxon/option/axiom
%endif
find net -name '*.java' | LC_ALL=C sort > sources
javac -J-Xmx2g --release 17 -encoding UTF-8 -cp "$cp" -d classes @sources
mkdir -p classes/META-INF/services
cp -a net/sf/saxon/data classes/net/sf/saxon/
echo net.sf.saxon.TransformerFactoryImpl > classes/META-INF/services/javax.xml.transform.TransformerFactory
echo net.sf.saxon.xpath.XPathFactoryImpl > classes/META-INF/services/javax.xml.xpath.XPathFactory
jar --create --file Saxon-HE.jar -C classes .
%mvn_artifact -DrequiresJava=17 pom.xml Saxon-HE.jar

%install
%mvn_install

%files -f .mfiles
%license MPL-2.0.txt

%changelog
%autochangelog
