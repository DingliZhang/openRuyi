# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jaxen_version 2.0.0

Name:           jdom
Version:        1.1.3
Release:        %autorelease
Summary:        JDOM 1 Java XML document model
License:        Saxpath AND BSD-3-Clause
URL:            https://www.jdom.org/
VCS:            git:https://github.com/hunterhacker/jdom.git
#!RemoteAsset:  sha256:d471718c4ac7a1a2f10715b93cb3fcd2ecbab60384b73ad1c089712e47bd8d1f
Source0:        https://www.jdom.org/dist/binary/archive/jdom-%{version}.tar.gz
#!RemoteAsset:  sha256:e3a8e75ccc7d4c8bd07e36f52a0c18a199188710731bcf1a38c552de90ead14c
Source1:        https://github.com/jaxen-xpath/jaxen/archive/refs/tags/v%{jaxen_version}.tar.gz#/jaxen-%{jaxen_version}.tar.gz
#!RemoteAsset:  sha256:59636ecfc3a66c0c1481c1fd00afa13180211b20571ebb330634543c4a99ea20
Source2:        https://maven.aliyun.com/repository/central/org/jdom/jdom/%{version}/jdom-%{version}.pom
Source3:        JdomXPathSmoke.java
# Backport JDOM's SAX configuration handling from openSUSE.
Patch1000:      1000-use-upstream-sax-feature-mapping.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=ISO-8859-1

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen) = %{jaxen_version}
Requires:       mvn(jaxen:jaxen) = %{jaxen_version}
Provides:       bundled(jaxen-jdom-adapter) = %{jaxen_version}

%description
JDOM 1 supplies an in-memory Java XML model, SAX and DOM conversion,
XML writing, and XPath queries.

%prep
%autosetup -n jdom -a 1 -p1
cp -p %{SOURCE2} pom.xml

# The legacy adapter and JDOM's XPath implementation compile together.
# Put the adapter in a JDOM namespace to allow the full Jaxen RPM alongside.
install -d src/java/org/jdom/xpath/jaxen
cp -p jaxen-%{jaxen_version}/core/src/java/main/org/jaxen/jdom/*.java \
    src/java/org/jdom/xpath/jaxen/
sed -i 's/org\.jaxen\.jdom/org.jdom.xpath.jaxen/g' \
    src/java/org/jdom/xpath/JaxenXPath.java src/java/org/jdom/xpath/jaxen/*.java
cp -p jaxen-%{jaxen_version}/LICENSE.txt LICENSE-jaxen.txt

%pom_change_dep jaxen:jaxen jaxen:jaxen:%{jaxen_version}
# External parser adapters load by name. The default SAX provider is in the JDK.
%pom_remove_dep xerces:xercesImpl
sed -i '/<\/project>/i\  <build><sourceDirectory>src/java</sourceDirectory></build>' pom.xml

install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 LICENSE-jaxen.txt src/main/resources/META-INF/LICENSE-jaxen.txt

%mvn_alias org.jdom:jdom jdom:jdom org.jdom:jdom-legacy

%check
java -cp "target/jdom-%{version}.jar:$(xmvn-resolve jaxen:jaxen)" %{SOURCE3}

%files -f .mfiles
%doc CHANGES.txt README.txt
%license LICENSE.txt LICENSE-jaxen.txt

%changelog
%autochangelog
