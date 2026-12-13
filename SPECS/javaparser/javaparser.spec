# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javaparser
Version:        3.28.0
Release:        %autorelease
Summary:        Java source parser and abstract syntax tree library
License:        LGPL-3.0-or-later OR Apache-2.0
URL:            https://javaparser.org/
VCS:            git:https://github.com/javaparser/javaparser.git
#!RemoteAsset:  sha256:6517c326a2500ca82bf6ab383372466461d5162b82da55cd6760856518842d15
Source0:        https://codeload.github.com/javaparser/javaparser/tar.gz/refs/tags/javaparser-parent-%{version}#/javaparser-javaparser-parent-%{version}.tar.gz
Patch2000:      2000-use-distribution-tools-in-parser-tests.patch
BuildArch:      noarch
BuildSystem:    maven

# Upstream reflection tests enumerate JDK classes and support JDKs 8 to 18.
# The separate BDD module requires JBehave.
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Djvm=%{_jvmdir}/java-17-openjdk/bin/java -pl :javaparser-core-testing,:javaparser-symbol-solver-testing,:javaparser-core-serialization -am

BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.eclipse.parsson:parsson)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.14.2)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.mockito:mockito-inline)

%description
JavaParser reads Java source files into an abstract syntax tree. It
supports source analysis, transformation and pretty printing.

%package symbol-solver
Summary:        Symbol resolution for JavaParser

%description symbol-solver
The symbol solver resolves types, methods and fields referenced by an
abstract syntax tree using source files, loaded classes or JARs.

%package serialization
Summary:        JSON serialization for JavaParser

%description serialization
The serialization module reads and writes JavaParser syntax trees with
Jakarta JSON Processing.

%prep
%autosetup -p1 -n javaparser-javaparser-parent-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
find scripts -name '*.jar' -delete
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin -r :jacoco-maven-plugin

# Use the distribution JavaCC plugin with the upstream grammar.
%pom_xpath_inject 'pom:plugin[pom:artifactId="ph-javacc-maven-plugin"]' '<version>any</version>' javaparser-core
sed -i -e 's/com[.]helger[.]maven/org.codehaus.mojo/g' \
    -e 's/ph-javacc-maven-plugin/javacc-maven-plugin/g' javaparser-core/pom.xml
%pom_remove_plugin :templating-maven-plugin javaparser-core
%pom_xpath_inject pom:project/pom:build '
  <resources>
    <resource>
      <directory>src/main/java-templates</directory>
      <filtering>true</filtering>
      <targetPath>${project.build.directory}/generated-sources/java-templates</targetPath>
    </resource>
  </resources>' javaparser-core
%pom_xpath_inject pom:sources '<source>${project.build.directory}/generated-sources/java-templates</source>' javaparser-core

# The optional bulk parser downloads OpenJDK using a standalone main method.
# Use the JDK for that helper instead of pulling in the Kotlin HTTP client.
%pom_remove_dep com.squareup.okhttp3:okhttp javaparser-core-testing

# Only the serialization tests use the Jupiter engine.
%pom_xpath_inject 'pom:dependency[pom:artifactId="junit-jupiter-engine"]' \
    '<scope>test</scope>' javaparser-core-serialization

# Load the agent from the installed package instead of a private repository.
%pom_xpath_set -- pom:properties/pom:argLine "-javaagent:%{_javadir}/byte-buddy/byte-buddy-agent.jar"
sed -i 's/@{jacoco.javaagent}/${argLine}/g' javaparser-{core,symbol-solver}-testing/pom.xml

%mvn_package :javaparser-symbol-solver-core symbol-solver
%mvn_package :javaparser-core-serialization serialization
%mvn_package :javaparser-core-testing __noinstall
%mvn_package :javaparser-symbol-solver-testing __noinstall

%files -f .mfiles
%doc readme.md
%license LICENSE LICENSE.APACHE LICENSE.GPL LICENSE.LGPL

%files symbol-solver -f .mfiles-symbol-solver
%license LICENSE LICENSE.APACHE LICENSE.GPL LICENSE.LGPL

%files serialization -f .mfiles-serialization
%license LICENSE LICENSE.APACHE LICENSE.GPL LICENSE.LGPL

%changelog
%autochangelog
