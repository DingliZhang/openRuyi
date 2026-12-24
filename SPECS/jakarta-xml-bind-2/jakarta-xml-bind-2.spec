# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-xml-bind-2
Version:        2.3.9
Release:        %autorelease
Summary:        Java XML Binding reference runtime and typed XML writer
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-ri
VCS:            git:https://github.com/eclipse-ee4j/jaxb-ri.git
#!RemoteAsset:  sha256:b62ef7cb32b91acb19d7ac6bd30dda2abef90cecedf8392cf23f4465bd7429d0
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-ri/tar.gz/refs/tags/%{version}-RI#/jaxb-ri-%{version}-RI.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8
BuildOption(build):  -f
BuildOption(build):  jaxb-ri/pom.xml
BuildOption(build):  -pl
BuildOption(build):  runtime/impl
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime)
BuildRequires:  mvn(com.sun.xml.fastinfoset:FastInfoset)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex)

%description
The JAXB 2 reference runtime marshals Java objects to XML and unmarshals
XML documents using the javax.xml.bind API. It includes the TXW2 typed
XML writer.

%prep
%autosetup -n jaxb-ri-%{version}-RI
mkdir -p jaxb-ri/common-resources/legal
cp {LICENSE,NOTICE}.md jaxb-ri/common-resources/legal/
cp -a jaxb-ri/tools/config jaxb-ri/common-resources/
%pom_xpath_set pom:project.build.commonResourcesDirectory '${maven.multiModuleProjectDirectory}/common-resources' jaxb-ri
%pom_xpath_remove "pom:plugin/pom:dependencies/pom:dependency[pom:artifactId='ant-junit']" jaxb-ri
%pom_remove_plugin :maven-assembly-plugin jaxb-ri
%pom_remove_plugin :maven-dependency-plugin jaxb-ri
%pom_remove_plugin :maven-enforcer-plugin jaxb-ri
%pom_remove_plugin :buildnumber-maven-plugin jaxb-ri
%pom_remove_plugin :maven-source-plugin jaxb-ri
%pom_xpath_remove pom:Implementation-Build-Id jaxb-ri/runtime/impl
%pom_xpath_remove pom:Git-Revision jaxb-ri

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
