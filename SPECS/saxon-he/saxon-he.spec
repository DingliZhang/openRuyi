# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global commit 45924081b69cabf8e55baafcfb1833f7c544b823
%bcond axiom 0

Name:           saxon-he
Version:        10.9
Release:        %autorelease
Summary:        Saxon Home Edition XSLT, XPath and XQuery processor
License:        MPL-2.0
URL:            https://www.saxonica.com/
VCS:            git:https://github.com/Saxonica/Saxon-HE.git
#!RemoteAsset:  sha256:5d44af4dd64f76afe0c899ab4414fca9c5f4009641c544d61bc7ff31e4e49010
Source0:        https://raw.githubusercontent.com/Saxonica/Saxon-HE/%{commit}/10/source/saxon10-9source.zip
#!RemoteAsset:  sha256:eb4eb1533385e819a2dcbe83fa2bad8fc0c15877e7783f3e49c5a1348040b56f
Source1:        https://maven.aliyun.com/repository/central/net/sf/saxon/Saxon-HE/%{version}/Saxon-HE-%{version}.pom
#!RemoteAsset:  sha256:fab3dd6bdab226f1c08630b1dd917e11fcb4ec5e1e020e2c16f83a0a13863e85
Source2:        https://www.mozilla.org/media/MPL/2.0/index.815ca599c9df.txt#/MPL-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.ibm.icu:icu4j)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(org.dom4j:dom4j)
BuildRequires:  mvn(org.jdom:jdom2)
BuildRequires:  mvn(xml-resolver:xml-resolver)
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
# The Java source archive implements the JDOM 2 adapter only.
%pom_remove_dep org.jdom:jdom
%pom_change_dep dom4j:dom4j org.dom4j:dom4j
%pom_add_dep xml-resolver:xml-resolver
%pom_remove_dep org.apache.ws.commons.axiom:
%if %{with axiom}
%pom_add_dep org.apache.ws.commons.axiom:axiom-api '<optional>true</optional>'
%else
rm -r net/sf/saxon/option/axiom
%endif
mkdir -p src/main/{java,resources/net/sf/saxon,resources/META-INF/services}
mv net/sf/saxon/data src/main/resources/net/sf/saxon/
mv net src/main/java/
echo net.sf.saxon.TransformerFactoryImpl > src/main/resources/META-INF/services/javax.xml.transform.TransformerFactory
echo net.sf.saxon.xpath.XPathFactoryImpl > src/main/resources/META-INF/services/javax.xml.xpath.XPathFactory

%files -f .mfiles
%license MPL-2.0.txt

%changelog
%autochangelog
