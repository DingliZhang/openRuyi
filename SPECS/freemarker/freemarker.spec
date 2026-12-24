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
BuildRequires:  mvn(org.apache.tomcat:tomcat-el-api)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(jakarta.servlet.jsp:jakarta.servlet.jsp-api:3)
BuildRequires:  mvn(org.apache.tomcat:tomcat-servlet-api)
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

# Apply the Jakarta source mappings from build.gradle.kts to a separate
# copy, keeping the original Java EE servlet and JSP integration intact.
fm=src/main/java/freemarker
jakarta=$fm/ext/jakarta
mkdir -p "$jakarta"
cp -a "$fm"/ext/{jsp,servlet} "$jakarta/"
cp -p "$fm/cache/WebappTemplateLoader.java" "$jakarta/servlet/"
find "$jakarta" -name '*.java' -exec sed -i \
    -e 's/freemarker\.ext\.jsp/freemarker.ext.jakarta.jsp/g' \
    -e 's/freemarker\.ext\.servlet/freemarker.ext.jakarta.servlet/g' \
    -e 's|freemarker/ext/jsp|freemarker/ext/jakarta/jsp|g' \
    -e 's|freemarker/ext/servlet|freemarker/ext/jakarta/servlet|g' \
    -e 's/package freemarker\.cache/package freemarker.ext.jakarta.servlet/' \
    -e 's/freemarker\.cache\.WebappTemplateLoader/freemarker.ext.jakarta.servlet.WebappTemplateLoader/g' \
    -e 's/javax\.servlet/jakarta.servlet/g' -e 's/javax\.el/jakarta.el/g' \
    -e 's|http://java.sun.com/jsp/jstl/core|jakarta.tags.core|g' \
    -e 's|http://java.sun.com/jsp/jstl/functions|jakarta.tags.functions|g' \
    -e '/^\/\/ #if jakarta/,/^\/\/ #endif jakarta/s|^//import |import |' {} +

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
%pom_add_dep org.apache.tomcat:tomcat-el-api:any:provided
%pom_add_dep org.apache.tomcat:tomcat-servlet-api:any:provided
%pom_add_dep jakarta.servlet.jsp:jakarta.servlet.jsp-api:3:provided

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
