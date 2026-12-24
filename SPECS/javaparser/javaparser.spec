# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           javaparser
Version:        3.29.0
Release:        %autorelease
Summary:        Java source parser and abstract syntax tree library
License:        LGPL-3.0-or-later OR Apache-2.0
URL:            https://javaparser.org/
VCS:            git:https://github.com/javaparser/javaparser.git
#!RemoteAsset:  sha256:0262f716233908cf4dcc4f9c4f315499f09a802382f39c5206f7c7986149aa13
Source0:        https://codeload.github.com/javaparser/javaparser/tar.gz/refs/tags/javaparser-parent-%{version}#/javaparser-javaparser-parent-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
# The compiler plugin needs JavaParser before Maven can build itself.
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
%endif
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.javassist:javassist)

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
%autosetup -n javaparser-javaparser-parent-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
find scripts -name '*.jar' -delete
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin -r :jacoco-maven-plugin
%if %{with bootstrap}
# The Bnd Maven plugin requires JavaParser via the compiler plugin.
# Let Felix run Bnd with the same module and bundle instructions.
%pom_remove_plugin -r :bnd-maven-plugin
for module in javaparser-{core,core-serialization,symbol-solver-core}; do
    %pom_add_plugin org.apache.felix:maven-bundle-plugin "$module" '
      <executions><execution>
        <phase>process-classes</phase>
        <goals><goal>manifest</goal></goals>
      </execution></executions>
      <configuration><instructions>
        <Bundle-SymbolicName>${project.groupId}.${project.artifactId}</Bundle-SymbolicName>
        <Automatic-Module-Name>${jpms.moduleName}</Automatic-Module-Name>
        <_exportcontents>${osgi.export}</_exportcontents>
        <_nodefaultversion>true</_nodefaultversion>
        <Bundle-DocURL>https://javaparser.org</Bundle-DocURL>
      </instructions></configuration>'
done
%endif

# JavaCC 7 appends a fallback throw after this recovery production.
# Use its conditional return idiom so the generated code is reachable.
sed -i 's/return new MethodDeclaration(range(begin, token())/if (true) return new MethodDeclaration(range(begin, token())/' \
    javaparser-core/src/main/javacc/java.jj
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

# Only the serialization tests use the Jupiter engine.
%pom_xpath_inject 'pom:dependency[pom:artifactId="junit-jupiter-engine"]' \
    '<scope>test</scope>' javaparser-core-serialization

%pom_remove_dep org.junit:junit-bom

%mvn_package :javaparser-symbol-solver-core symbol-solver
%mvn_package :javaparser-core-serialization serialization

%build
%mvn_build -j -f -- -Dmaven.compiler.release=8 \
    -pl :javaparser-core-serialization,:javaparser-symbol-solver-core -am

%install
%mvn_install

%files -f .mfiles
%doc readme.md
%license LICENSE LICENSE.APACHE LICENSE.GPL LICENSE.LGPL

%files symbol-solver -f .mfiles-symbol-solver
%license LICENSE LICENSE.APACHE LICENSE.GPL LICENSE.LGPL

%files serialization -f .mfiles-serialization
%license LICENSE LICENSE.APACHE LICENSE.GPL LICENSE.LGPL

%changelog
%autochangelog
