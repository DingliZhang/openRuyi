# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetbrains-annotations
Version:        26.1.0
Release:        %autorelease
Summary:        JetBrains annotations for Java code analysis
License:        Apache-2.0
URL:            https://github.com/JetBrains/java-annotations
VCS:            git:https://github.com/JetBrains/java-annotations.git
#!RemoteAsset:  sha256:07b7d2490ee5fbdcb8c153b58cb0adfd9d72fbc5f94f43d71c67b52e35d9f07c
Source0:        https://codeload.github.com/JetBrains/java-annotations/tar.gz/refs/tags/%{version}#/java-annotations-%{version}.tar.gz
#!RemoteAsset:  sha256:f8dc50cf3aac4bcec740a90955f2800e41251e9c403630b75b752d3b6ef5bee2
Source1:        https://maven.aliyun.com/repository/central/org/jetbrains/annotations/%{version}/annotations-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local

%description
Java annotations for documenting nullability, thread use, API stability
and other contracts that can be checked by static analysis tools.

%prep
%autosetup -n java-annotations-%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} pom.xml
# The JVM target contains Java 8 annotations and a Java 9 module descriptor.
mv src/jvmMain src/main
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
        <multiReleaseOutput>true</multiReleaseOutput>
      </configuration>
    </execution>
  </executions>'
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive><manifestEntries><Multi-Release>true</Multi-Release></manifestEntries></archive>
  </configuration>'

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE.txt

%changelog
%autochangelog
