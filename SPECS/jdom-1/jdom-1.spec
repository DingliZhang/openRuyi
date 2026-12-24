# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdom-1
Version:        1.1.3
Release:        %autorelease
Summary:        JDOM 1 Java XML document model
License:        Saxpath
URL:            https://www.jdom.org/
VCS:            git:https://github.com/hunterhacker/jdom.git
#!RemoteAsset:  sha256:d03b383d96e8c3a0a3857f023683e413a4b1702a40fb1ef679d21d71e60d004b
Source0:        https://codeload.github.com/hunterhacker/jdom/tar.gz/refs/tags/jdom-%{version}#/jdom-jdom-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Backport JDOM's SAX configuration handling from openSUSE.
# https://github.com/hunterhacker/jdom/pull/188
Patch1000:      1000-use-upstream-sax-feature-mapping.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(xerces:xercesImpl)
Requires:       mvn(jaxen:jaxen)

%description
JDOM 1 supplies an in-memory Java XML model, SAX and DOM conversion,
XML writing, and XPath queries.

%prep
%autosetup -n jdom-jdom-%{version} -p1
find . -name '*.jar' -delete

# Expand the same POM template as the upstream release build.
sed -e 's/@artifactID@/jdom/' -e 's/@version@/%{version}/' -e 's/@jdk@/1.2/' \
    maven.pom > pom.xml
%pom_xpath_inject pom:properties '<project.build.sourceEncoding>ISO-8859-1</project.build.sourceEncoding>'
%pom_xpath_inject pom:project '<build>
  <sourceDirectory>core/src/java</sourceDirectory>
</build>'
install -Dpm 0644 core/LICENSE.txt src/main/resources/META-INF/LICENSE.txt
%mvn_alias org.jdom:jdom jdom:jdom org.jdom:jdom-legacy

%files -f .mfiles
%doc core/CHANGES.txt core/README.txt
%license core/LICENSE.txt

%changelog
%autochangelog
