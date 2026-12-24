# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           fop
Version:        2.12
Release:        %autorelease
Summary:        Apache XSL-FO formatter and graphics transcoder
License:        Apache-2.0
URL:            https://xmlgraphics.apache.org/fop/
VCS:            git:https://github.com/apache/xmlgraphics-fop.git
#!RemoteAsset:  sha256:5511adf985e53ed8c0a3dff0b9d7777e0a3ae3fd75376554a2a31d3aca308190
Source0:        https://archive.apache.org/dist/xmlgraphics/fop/source/fop-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.thoughtworks.qdox:qdox)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(net.sf.saxon:Saxon-HE)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.pdfbox:fontbox)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-anim)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-awt-util)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-bridge)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-codec)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-extension)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-gvt)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-transcoder)
BuildRequires:  mvn(org.apache.xmlgraphics:xmlgraphics-commons)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:xml-maven-plugin)

%description
Apache FOP formats XML documents using XSL Formatting Objects. It
includes PDF and print renderers, font and complex-script processing,
and the Apache XML Graphics transcoder.

%patchlist
# Generate event metadata using the distribution QDox API.
2000-adapt-event-collector-to-qdox-2.patch

%prep
%autosetup -p1
# Build the formatter and transcoders from the unshaded libraries.
%pom_disable_module fop-transcoder-allinone
%pom_disable_module fop-sandbox
%pom_disable_module fop-servlet
# The Ant task generating event metadata needs QDox during compilation.
%pom_change_dep com.thoughtworks.qdox:qdox ::any:provided fop-core
%pom_xpath_remove -r "pom:dependency[pom:scope='test']"
%pom_xpath_remove -r "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-checkstyle-plugin' or pom:artifactId='spotbugs-maven-plugin' or pom:artifactId='maven-surefire-plugin']"
%pom_xpath_remove -r '/pom:project/pom:profiles'
%pom_remove_plugin :maven-dependency-plugin fop
%pom_remove_plugin :maven-antrun-plugin fop-events
%pom_remove_plugin :maven-assembly-plugin fop-transcoder
%pom_change_dep :bcpkix-jdk15to18 org.bouncycastle:bcpkix-jdk18on:any fop-core
%pom_change_dep :bcprov-jdk15to18 org.bouncycastle:bcprov-jdk18on:any fop-core
%pom_xpath_set "pom:plugin/pom:dependencies/pom:dependency[pom:groupId='net.sf.saxon']/pom:artifactId" Saxon-HE fop-core
# Java Advanced Imaging is an optional legacy backend. FOP selects the
# built-in monochrome converter when the JAI classes are not present.
%pom_remove_dep javax.media:jai-core fop-core
%pom_remove_dep com.sun.media:jai-codec fop-core
rm fop-core/src/main/java/org/apache/fop/util/bitmap/JAIMonochromeBitmapConverter.java

# The JDK byte array stream retains the checked write(byte[]) contract
# used by the PDF output intent and image palette encoders.
sed -i 's/import org.apache.commons.io.output.ByteArrayOutputStream;/import java.io.ByteArrayOutputStream;/' \
    fop-core/src/main/java/org/apache/fop/{pdf/PDFOutputIntent,render/pdf/AbstractImageAdapter}.java

%files -f .mfiles
%doc README
%license LICENSE NOTICE

%changelog
%autochangelog
