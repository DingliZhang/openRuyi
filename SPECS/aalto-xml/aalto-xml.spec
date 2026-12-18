# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aalto-xml
Version:        1.4.0
Release:        %autorelease
Summary:        Asynchronous StAX and SAX XML parser
License:        Apache-2.0
URL:            https://github.com/FasterXML/aalto-xml
VCS:            git:https://github.com/FasterXML/aalto-xml.git
#!RemoteAsset:  sha256:e7908b63e6f3f8395104884900d4b5a50699178bc22db1a287d7572c64c3cf2a
Source0:        https://codeload.github.com/FasterXML/aalto-xml/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
Aalto provides synchronous and non-blocking XML readers for Java.
It supports the StAX2 extensions and the SAX API.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :central-publishing-maven-plugin
# Compile the supplied descriptor directly with the modular JDK.
%pom_remove_plugin :moditect-maven-plugin
%pom_add_plugin :maven-compiler-plugin . '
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
          <arg>com.fasterxml.aalto=${project.build.outputDirectory}</arg>
        </compilerArgs>
      </configuration>
    </execution>
  </executions>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <configuration><instructions>
  <_includeresource>module-info.class=target/classes/module-info.class</_includeresource>
  </instructions></configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
