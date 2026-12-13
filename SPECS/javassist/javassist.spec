# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javassist
Version:        3.30.2
Release:        %autorelease
Summary:        Java bytecode manipulation library
License:        MPL-1.1 OR LGPL-2.1-or-later OR Apache-2.0
URL:            https://www.javassist.org/
VCS:            git:https://github.com/jboss-javassist/javassist.git
%global tag rel_%{lua:print((rpm.expand("%{version}"):gsub("%.", "_")))}_ga
#!RemoteAsset:  sha256:4e91ce9cf454e0c441d1c6114fa414a09bc022dad82801d3ae0d24891b75ea2d
Source0:        https://codeload.github.com/jboss-javassist/javassist/tar.gz/refs/tags/%{tag}#/javassist-%{tag}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest)

%description
Javassist provides source-level and bytecode-level APIs for creating and
modifying Java classes. It can transform class files at load time.

%prep
%autosetup -n %{name}-%{tag}
find . -type f \( -name '*.jar' -o -name '*.class' \) -delete
# The compiler and file system provider are part of the modular JDK.
%pom_xpath_remove 'pom:profile[pom:dependencies/pom:dependency[pom:groupId="com.sun" and pom:artifactId="tools"]]'
%pom_remove_plugin :maven-source-plugin
%pom_change_dep :hamcrest-all org.hamcrest:hamcrest:any:test
# Upstream checks Thread.stop since Thread.suspend is absent on JDK 25.
sed -i '/void testDeprecatedAttribute()/,/^    }/s/getDeclaredMethod("suspend")/getDeclaredMethod("stop")/' \
    src/test/javassist/bytecode/BytecodeTest.java

# Class path tests open the library as a JAR before the package phase.
%pom_add_plugin :maven-antrun-plugin . '
  <executions>
    <execution>
      <id>test-class-path</id>
      <phase>process-classes</phase>
      <goals><goal>run</goal></goals>
      <configuration>
        <target><jar destfile="javassist.jar" basedir="${project.build.outputDirectory}"/></target>
      </configuration>
    </execution>
  </executions>'

%build -p
# Rebuild the fixtures documented by the upstream tests.
fixtures=src/test/resources
mkdir -p target/fixtures/{empty,simple}
jar --create --file "$fixtures/empty.jar" -C target/fixtures/empty .
sed -n '/^package com[.]test;/,/^}/p' "$fixtures/Readme.txt" > target/fixtures/Test.java
javac --release 8 -d target/fixtures/simple target/fixtures/Test.java
jar --create --file "$fixtures/simple.jar" -C target/fixtures/simple .
sed -n '/\/\/public class Java21InnerClassWithoutParameters/,/\/\/}/s@^ *//@@p' \
    src/test/javassist/JvstTest5.java > target/fixtures/Java21InnerClassWithoutParameters.java
javac --release 21 -d "$fixtures" target/fixtures/Java21InnerClassWithoutParameters.java

%files -f .mfiles
%doc README.md Changes.md
%license License.html

%changelog
%autochangelog
