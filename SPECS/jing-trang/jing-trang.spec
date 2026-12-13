# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global schema_commit 1fc8c8d337c2c75b6b15b281f2c69e86110e475f

Name:           jing-trang
Version:        20241231
Release:        %autorelease
Summary:        RELAX NG validation and schema conversion libraries
License:        BSD-3-Clause
URL:            https://relaxng.org/
VCS:            git:https://github.com/relaxng/jing-trang.git
#!RemoteAsset:  sha256:d2c2e2f481ed36fc65d10969c53ba8535d51b7617b505dffcab1293e38b867e9
Source0:        https://codeload.github.com/relaxng/jing-trang/tar.gz/refs/tags/V%{version}#/%{name}-V%{version}.tar.gz
#!RemoteAsset:  sha256:1010dbb295046c3a8fb593dc62d17c4c75635a39c9dbcd1161b62a394ddcdc12
Source1:        https://maven.aliyun.com/repository/central/org/relaxng/jing/%{version}/jing-%{version}.pom
#!RemoteAsset:  sha256:a4f67dedfffd3aeebaf8905c909f6cd8bf68db3a471fde33cec1ab824ddb3940
Source2:        https://maven.aliyun.com/repository/central/org/relaxng/trang/%{version}/trang-%{version}.pom
# RELAX NG submodule pinned by the release tag, needed by ant validate.
#!RemoteAsset:  sha256:3846c67ec9762188b2b1d66ccff8f4e7333f8e9e126e262d0c02797ef5e089df
Source3:        https://codeload.github.com/relaxng/relaxng.org/tar.gz/%{schema_commit}#/relaxng.org-%{schema_commit}.tar.gz
# Use XSLT result-document for test data and Ant for empty directories.
Patch2000:      2000-split-test-data-with-standard-xslt.patch
Patch2001:      2001-report-schematron-compilation-errors-through-sax.patch
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(isorelax:isorelax)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(net.sf.saxon:Saxon-HE)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.testng:testng)
BuildRequires:  mvn(org.testng:testng-ant)
BuildRequires:  mvn(xalan:serializer)
BuildRequires:  mvn(xalan:xalan)
BuildRequires:  mvn(xerces:xercesImpl)
BuildRequires:  mvn(xml-apis:xml-apis)
BuildRequires:  mvn(xml-resolver:xml-resolver)

%description
Jing validates XML documents against RELAX NG schemas written in either
XML or compact syntax. Trang converts between RELAX NG, XML Schema and
DTD formats.

%prep
%autosetup -a 3 -N
sed -i 's/[[:blank:]]*$//' test/saxon.xsl
%autopatch -p1
rmdir relaxng.org
mv relaxng.org-%{schema_commit} relaxng.org
sed -i '/<exec executable="git">/,/<\/exec>/d' build.xsl
# Regenerate the compact syntax parser and the shared modules with system tools.
rm lib/*.jar
ln -s "$(xmvn-resolve org.apache.ant:ant)" lib/ant.jar
ln -s "$(xmvn-resolve net.java.dev.javacc:javacc)" lib/javacc.jar
ln -s "$(xmvn-resolve net.sf.saxon:Saxon-HE)" lib/saxon9.jar
ln -s "$(xmvn-resolve isorelax:isorelax)" lib/isorelax.jar
ln -s "$(xmvn-resolve xml-resolver:xml-resolver)" lib/resolver.jar
ln -s "$(xmvn-resolve xerces:xercesImpl)" lib/xercesImpl.jar
ln -s "$(xmvn-resolve xml-apis:xml-apis)" lib/xml-apis.jar
ln -s "$(xmvn-resolve xalan:xalan)" lib/xalan.jar
ln -s "$(xmvn-resolve xalan:serializer)" lib/serializer.jar
ln -s "$(xmvn-resolve org.testng:testng)" lib/testng.jar
ln -s "$(xmvn-resolve org.testng:testng-ant)" lib/testng-ant.jar
ln -s "$(xmvn-resolve com.beust:jcommander)" lib/jcommander.jar
ln -s "$(xmvn-resolve org.slf4j:slf4j-api)" lib/slf4j-api.jar
# Recent TestNG releases ship the Ant task separately.
sed -i '/<taskdef name="testng"/,/<\/taskdef>/ {
    /<classpath>/a\
        <pathelement location="${{lib.dir}}/testng-ant.jar"/>\
        <pathelement location="${{lib.dir}}/jcommander.jar"/>\
        <pathelement location="${{lib.dir}}/slf4j-api.jar"/>
}
/<testng workingDir=/,/<\/testng>/ {
    /<classpath>/a\
        <pathelement location="${{lib.dir}}/testng.jar"/>\
        <pathelement location="${{lib.dir}}/jcommander.jar"/>\
        <pathelement location="${{lib.dir}}/slf4j-api.jar"/>
}' build.xsl
# In Ant the XSLT classpath must be a sibling of the factory.
sed -i 's|<factory name="net.sf.saxon.TransformerFactoryImpl">|<factory name="net.sf.saxon.TransformerFactoryImpl"/>|; /<\/factory>/d' build.xsl
# Both Schematron factories use net.sf.saxon.TransformerFactoryImpl.
sed -i 's/lib="saxon"/lib="saxon9"/g' mod/schematron/mod.xml
sed -i '/<attribute name="Class-Path"/,+1d' mod/jing/mod.xml

# Record the system dependencies used by Jing's resolver and schema readers.
cp -p %{SOURCE1} pom.xml
%pom_add_dep xml-resolver:xml-resolver
%pom_add_dep xerces:xercesImpl
%pom_add_dep org.apache.ant:ant '<optional>true</optional>'
%pom_add_dep xalan:xalan '<optional>true</optional>'

%build
ant ant-jar
%mvn_artifact pom.xml build/jing.jar
%mvn_artifact %{SOURCE2} build/trang.jar

%install
%mvn_install

%check
ant -f modbuild.xml -Dlib.dir=lib test
ant validate

%files -f .mfiles
%doc README.adoc
%license copying.txt

%changelog
%autochangelog
