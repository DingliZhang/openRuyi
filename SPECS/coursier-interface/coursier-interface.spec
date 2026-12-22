# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global dependency_version 0.3.4

Name:           coursier-interface
Version:        1.0.31
Release:        %autorelease
Summary:        Java interface to the Coursier dependency resolver
License:        Apache-2.0
URL:            https://github.com/coursier/coursier
VCS:            git:https://github.com/coursier/coursier.git
#!RemoteAsset:  sha256:7e92b3bf58415ed38b44da14045952ebf4b0f12b82222873604d1a25344ca393
Source0:        https://codeload.github.com/coursier/coursier/tar.gz/refs/tags/interface-v%{version}#/coursier-interface-%{version}.tar.gz
#!RemoteAsset:  sha256:028c8653bd5d37d7c31e9b7954cd0482f788f1113fecfd343762aa4ce7be26ec
Source1:        https://maven.aliyun.com/repository/central/io/get-coursier/interface/%{version}/interface-%{version}.pom
#!RemoteAsset:  sha256:223875db824881e10540cd6c4d2bfc268359924389519b2b223da6a3d62e9b53
Source2:        https://codeload.github.com/coursier/dependency/tar.gz/refs/tags/v%{dependency_version}#/scala-coursier-dependency-%{dependency_version}.tar.gz
#!RemoteAsset:  sha256:582bafae309882a9bc73518a3612f050ec37da0779407e91f41e0a2d3cd761d4
Source3:        https://maven.aliyun.com/repository/central/io/get-coursier/dependency-interface_2.13/%{dependency_version}/dependency-interface_2.13-%{dependency_version}.pom
# Use the Coursier JVM provider without the relocated JNI setup.
Patch2001:      2001-use-unshaded-coursier-jni-check.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.get-coursier:coursier-archive-cache_2.13)
BuildRequires:  mvn(io.get-coursier:coursier-jvm_2.13)
BuildRequires:  mvn(io.get-coursier:coursier_2.13)
BuildRequires:  mvn(io.get-coursier:dependency_2.13)
BuildRequires:  mvn(io.get-coursier:versions_2.13)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Coursier's Java API resolves module coordinates, fetches artifacts and
manages JVM installations. The companion adapter converts parsed Scala
dependency coordinates to the Java API.

%prep
%autosetup -p1 -n coursier-interface-v%{version}
mv modules/interface .
cp -p %{SOURCE1} interface/pom.xml

# Coursier depends on the core parser, while its Java adapter depends on
# this API. Build just the adapter from the matching parser release here.
tar -xf %{SOURCE2} dependency-%{dependency_version}/{dependency-interface/src/main,LICENSE,README.md}
mv dependency-%{dependency_version}/dependency-interface .
cp -p %{SOURCE3} dependency-interface/pom.xml
cp -p dependency-%{dependency_version}/LICENSE LICENSE-dependency
cp -p dependency-%{dependency_version}/README.md README-dependency.md

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>io.get-coursier</groupId>
  <artifactId>coursier-interface-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>interface</module>
    <module>dependency-interface</module>
  </modules>
</project>
EOF
%mvn_package :coursier-interface-reactor __noinstall

# Use the system Coursier implementation and Scala runtime without shading.
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_add_dep "org.scala-lang:scala-library:$scala_version" interface
%pom_add_dep io.get-coursier:coursier_2.13 interface
%pom_add_dep io.get-coursier:coursier-jvm_2.13 interface
%pom_add_dep io.get-coursier:coursier-archive-cache_2.13 interface
%pom_add_dep io.get-coursier:versions_2.13 interface
%pom_change_dep org.slf4j:slf4j-api ::2 interface
%pom_change_dep io.get-coursier:interface ::%{version} dependency-interface
%pom_xpath_set "pom:dependency[pom:artifactId='scala-library']/pom:version" "$scala_version" dependency-interface

# scalac resolves the Java declarations before javac compiles the public API.
for module in interface dependency-interface; do
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode></configuration>
        <executions>
            <execution>
                <phase>process-resources</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%files -f .mfiles
%doc README.md README-dependency.md
%license LICENSE LICENSE-dependency

%changelog
%autochangelog
