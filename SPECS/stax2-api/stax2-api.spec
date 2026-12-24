# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           stax2-api
Version:        4.3.2
Release:        %autorelease
Summary:        Extensions to the Java Streaming API for XML
License:        BSD-2-Clause
URL:            https://github.com/FasterXML/stax2-api
VCS:            git:https://github.com/FasterXML/stax2-api.git
#!RemoteAsset:  sha256:11d6f1b82e2be4452e504bd56bc689465773715afe88079dc3c3cfa0e4507183
Source0:        https://codeload.github.com/FasterXML/stax2-api/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)

%description
StAX2 adds typed access, location information and schema validation to
the standard Java interfaces for reading and writing streaming XML.

%prep
%autosetup -n %{name}-%{name}-%{version}
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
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
          <arg>${jdk.module.name}=${project.build.outputDirectory}</arg>
        </compilerArgs>
      </configuration>
    </execution>
  </executions>'
%pom_xpath_inject pom:instructions '
  <_includeresource>module-info.class=target/classes/module-info.class</_includeresource>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
