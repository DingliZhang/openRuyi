# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           woodstox-core
Version:        7.3.0
Release:        %autorelease
Summary:        Streaming XML parser, generator and schema validator
License:        Apache-2.0
URL:            https://github.com/FasterXML/woodstox
VCS:            git:https://github.com/FasterXML/woodstox.git
#!RemoteAsset:  sha256:c9418d1cc9d30df52cf636e47dbee27c3c042dde6e3166a34cc158f12cf7d0d1
Source0:        https://codeload.github.com/FasterXML/woodstox/tar.gz/refs/tags/%{name}-%{version}#/woodstox-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(com.github.relaxng:relaxngDatatype)
BuildRequires:  mvn(isorelax:isorelax)
BuildRequires:  mvn(net.java.dev.msv:msv-core)
BuildRequires:  mvn(net.java.dev.msv:xsdlib)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.osgi:org.osgi.core)

%description
Woodstox implements StAX, StAX2 and SAX interfaces for reading and writing
XML. It validates streams against DTD, RELAX NG and XML Schema grammars.

%prep
%autosetup -n woodstox-%{name}-%{version}
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_change_dep org.osgi:osgi.core org.osgi:org.osgi.core:any:provided
# The Bnd library contains aQute.bnd.annotation.spi.ServiceProvider.
%pom_change_dep biz.aQute.bnd:biz.aQute.bnd.annotation biz.aQute.bnd:biz.aQute.bndlib:any:provided

# Resolve the schema implementations at runtime instead of embedding copies.
%pom_remove_plugin :maven-shade-plugin
%pom_change_dep com.sun.xml.bind.jaxb:isorelax isorelax:isorelax:any
%pom_change_dep relaxngDatatype:relaxngDatatype com.github.relaxng:relaxngDatatype:any
%pom_xpath_remove 'pom:dependencies/pom:dependency[not(pom:scope)]/pom:optional'
%pom_xpath_inject pom:instructions '
  <_includeresource>module-info.class=target/classes/module-info.class</_includeresource>'
# Bnd creates a mandatory Service Loader extender requirement from the
# annotations. Restore the upstream optional requirement after Bnd runs.
%pom_xpath_remove pom:instructions/pom:_removeheaders
%pom_add_plugin :maven-jar-plugin . '<configuration>
  <archive><manifestEntries>
    <Require-Capability>osgi.extender;filter:="(&amp;(osgi.extender=osgi.serviceloader.registrar)(version&gt;=1.0.0)(!(version&gt;=2.0.0)))";resolution:=optional,osgi.ee;filter:="(&amp;(osgi.ee=JavaSE)(version=1.8))"</Require-Capability>
  </manifestEntries></archive></configuration>'

# Compile the upstream descriptor against the separate validation modules.
%pom_remove_plugin :moditect-maven-plugin
sed -i '/requires transitive org.codehaus.stax2;/a\    requires msv.core;\n    requires xsdlib;\n    requires relaxngDatatype;\n    requires isorelax;\n    requires static org.osgi.core;' src/moditect/module-info.java
# The .dtd, .relaxng and .w3c suffixes select classpath resources.
# JPMS requires the common service type and a list of provider classes.
sed -i '/^    provides org.codehaus.stax2.validation.XMLValidationSchemaFactory.dtd /,/^    provides org.codehaus.stax2.validation.XMLValidationSchemaFactory.w3c /c\    provides org.codehaus.stax2.validation.XMLValidationSchemaFactory with\n        com.ctc.wstx.dtd.DTDSchemaFactory, com.ctc.wstx.msv.RelaxNGSchemaFactory, com.ctc.wstx.msv.W3CSchemaFactory;' src/moditect/module-info.java
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-compiler-plugin"]' '
  <executions>
    <execution>
      <id>module-info</id>
      <phase>prepare-package</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>9</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/moditect</compileSourceRoot>
        </compileSourceRoots>
        <compilerArgs>
          <arg>--patch-module</arg>
          <arg>com.ctc.wstx=${project.build.outputDirectory}</arg>
          <arg>--module-path</arg>
          <arg>%{_javadir}/stax2-api/stax2-api.jar:%{_javadir}/msv/msv-core.jar:%{_javadir}/msv/xsdlib.jar:%{_javadir}/relaxng-datatype-java/relaxngDatatype.jar:%{_javadir}/isorelax/isorelax.jar:%{_javadir}/osgi-core/org.osgi.core.jar</arg>
        </compilerArgs>
      </configuration>
    </execution>
  </executions>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
