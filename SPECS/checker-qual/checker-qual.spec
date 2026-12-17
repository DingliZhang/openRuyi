# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           checker-qual
Version:        3.55.1
Release:        %autorelease
Summary:        Type qualifier annotations for the Checker Framework
License:        MIT
URL:            https://checkerframework.org/
VCS:            git:https://github.com/typetools/checker-framework.git
#!RemoteAsset:  sha256:366ab51ba1da0bcd6dacf57a18270802465e3aed8b6f7ecf4b6ae8064fc3741f
Source0:        https://codeload.github.com/typetools/checker-framework/tar.gz/refs/tags/checker-framework-%{version}#/checker-framework-checker-framework-%{version}.tar.gz
#!RemoteAsset:  sha256:627d92aa92fd4d6bb8c2b56bcbb38543417f49d38b5a62fbdb4aeff551e7b760
Source1:        https://maven.aliyun.com/repository/central/org/checkerframework/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
This package contains the annotations and supporting classes used by
the Checker Framework to express type constraints in Java source code.

%prep
%setup -q -T -c
tar -xf %{SOURCE0} --strip-components=2 checker-framework-checker-framework-%{version}/checker-qual
cp -p %{SOURCE1} pom.xml
# Match the upstream Java 8 class files and top-level Java 9 descriptor.
mkdir src/main/moduleInfo
mv src/main/java/module-info.java src/main/moduleInfo/
%pom_add_plugin :maven-compiler-plugin . '
  <executions>
    <execution>
      <id>module-info</id>
      <phase>compile</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>9</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/main/moduleInfo</compileSourceRoot>
        </compileSourceRoots>
        <compilerArgs>
          <arg>--patch-module</arg>
          <arg>org.checkerframework.checker.qual=${project.build.outputDirectory}</arg>
        </compilerArgs>
      </configuration>
    </execution>
  </executions>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <executions>
    <execution>
      <phase>process-classes</phase>
      <goals><goal>manifest</goal></goals>
    </execution>
  </executions>
  <configuration>
    <instructions>
      <Bundle-SymbolicName>org.checkerframework.checker-qual</Bundle-SymbolicName>
      <Export-Package>*</Export-Package>
    </instructions>
  </configuration>'
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive>
      <manifestFile>${project.build.outputDirectory}/META-INF/MANIFEST.MF</manifestFile>
    </archive>
  </configuration>'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
