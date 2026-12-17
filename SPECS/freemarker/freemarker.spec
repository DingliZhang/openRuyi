# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           freemarker
Version:        2.3.35
Release:        %autorelease
Summary:        Template engine for Java
License:        Apache-2.0
URL:            https://freemarker.apache.org/
VCS:            git:https://github.com/apache/freemarker.git
#!RemoteAsset:  sha256:ab5b375ce74e99d5e90e27036920428a213b831a6f9c5a5f4da1876fa4d9ea50
Source0:        https://codeload.github.com/apache/freemarker/tar.gz/refs/tags/v%{version}#/freemarker-v%{version}.tar.gz
Source1:        freemarker.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  javacc
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.dom4j:dom4j)
BuildRequires:  mvn(org.jdom:jdom)
BuildRequires:  mvn(org.slf4j:log4j-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(xalan:xalan)

%description
Apache FreeMarker generates text from templates and Java data models.
It includes a template language, XML data model implementations, and
integration with the Java Servlet and JSP APIs.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
sed -i 's/@VERSION@/%{version}/' pom.xml
cp -a freemarker-core/src/main src/
cp -a freemarker-javax-servlet/src/main/java/. src/main/java/
cp -a src/main/resource-templates/. src/main/resources/
cp -a src/dist/jar/. src/main/resources/
cp -p NOTICE src/main/resources/META-INF/

# Use the public Xalan API and omit optional backends not in the distribution.
rm src/main/java/freemarker/{ext/dom/SunInternalXalanXPathSupport,ext/beans/JRebelClassChangeNotifier,log/_AvalonLoggerFactory}.java
rm -r src/main/java/freemarker/ext/rhino

# JDOM 1.1 distinguishes parent elements from document parents.
sed -i -e 's/pi.getValue(localName)/pi.getPseudoAttributeValue(localName)/' \
    -e '/Attribute/!s/\.getParent()/\.getParentElement()/g' \
    src/main/java/freemarker/ext/{jdom/NodeListModel,xml/_JdomNavigator}.java

# Apply the same overrides as compileJavacc in build.gradle.kts.
mkdir parser
javacc -OUTPUT_DIRECTORY=parser src/main/javacc/freemarker/core/FTL.jj
rm parser/{ParseException,TokenMgrError}.java
sed -i 's/enum/ENUM/g' parser/FMParser.java
sed -i 's/public interface FMParserConstants/interface FMParserConstants/' parser/FMParserConstants.java
sed -i 's/public class Token/class Token/' parser/Token.java
sed -i 's/public final class SimpleCharStream/final class SimpleCharStream/' parser/SimpleCharStream.java
cp -p parser/*.java src/main/java/freemarker/core/

for dep in commons-logging:commons-logging javax.servlet:javax.servlet-api \
           javax.servlet.jsp:javax.servlet.jsp-api jaxen:jaxen org.dom4j:dom4j \
           org.jdom:jdom org.slf4j:log4j-over-slf4j org.slf4j:slf4j-api xalan:xalan; do
    %pom_add_dep "$dep::provided"
done
%pom_add_dep jakarta.el:jakarta.el-api:3:provided

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
