# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-breeze
Version:        2.1.0
Release:        %autorelease
Summary:        Numerical processing and linear algebra for Scala
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/scalanlp/breeze
VCS:            git:https://github.com/scalanlp/breeze.git
#!RemoteAsset:  sha256:970f30458da3c369f5bbd0f17dd266acba211538b15cc917a0ee6f0d9e0df259
Source0:        https://codeload.github.com/scalanlp/breeze/tar.gz/refs/tags/releases/v%{version}#/scala-breeze-%{version}.tar.gz
#!RemoteAsset:  sha256:177004b1f90d4592a696726791955c49f942fcb01141d832638d7370e30436a1
Source1:        https://maven.aliyun.com/repository/central/org/scalanlp/breeze-macros_2.13/%{version}/breeze-macros_2.13-%{version}.pom
#!RemoteAsset:  sha256:cc989335ac234dfa0077ffe93e4fcb4dd39514a2f8fd5dc0ddca1bd447c5166e
Source2:        https://maven.aliyun.com/repository/central/org/scalanlp/breeze_2.13/%{version}/breeze_2.13-%{version}.pom
#!RemoteAsset:  sha256:a0116695a333fb84eadb4bb76cc9b3108f0f80c633cfa2caad3976dd3198bcd2
Source3:        https://raw.githubusercontent.com/scalanlp/breeze/4e13d50c4915d5a93acafeb988502aa1b0d42456/macros/src/main/scala/breeze/macros/expand.scala#/breeze-expand.scala
BuildArch:      noarch
BuildSystem:    maven

# Use the system OpenCSV reader builder and writer API.
Patch0:         2000-use-system-opencsv.patch
# Resolve Breeze operation singletons during template expansion.
Patch1:         2001-expand-operation-singletons.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.wendykierp:JTransforms)
BuildRequires:  mvn(com.opencsv:opencsv)
BuildRequires:  mvn(dev.ludovic.netlib:arpack)
BuildRequires:  mvn(dev.ludovic.netlib:blas)
BuildRequires:  mvn(dev.ludovic.netlib:lapack)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(net.sourceforge.f2j:arpack_combined_all)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.typelevel:spire_2.13)

%description
Breeze provides dense and sparse matrices, vectors, numerical
optimization, signal processing and statistical functions. This package
includes the Scala 2.13 library and its supporting macros.

%prep
%autosetup -n breeze-releases-v%{version} -N
cp -p %{SOURCE1} macros/pom.xml
cp -p %{SOURCE2} math/pom.xml

# The Scala 2 macro from upstream Breeze v1.1 expands the same annotated
# templates that the newer cross-Scala build processes through SBT.
cp -p %{SOURCE3} macros/src/main/scala/breeze/macros/expand.scala
%autopatch -p1
cp -a macros/src/main/scala_2/. macros/src/main/scala/
# Specialize operation signatures before scalac resolves implicit methods.
for source in $(grep -rl 'Op[.]' math/src/main/codegen); do
    sed -i '/^trait /i@breeze.macros.expandOperations' "$source"
done
for source in scala_2 scala_2.13+ codegen; do
    cp -a "math/src/main/$source/." math/src/main/scala/
done
sed -n '/Originally part of Scalaxy/,/^ \*\//p' \
    macros/src/main/scala/breeze/macros/AssertImpl.scala > LICENSE.scalaxy

# Scala 2.13 supplies the collection API used by the compatibility library.
%pom_remove_dep org.scala-lang.modules:scala-collection-compat_2.13 math
sed -i 's/^import scala.collection.compat._$/import scala.collection.BuildFrom/' \
    math/src/main/scala/breeze/{util/package,linalg/functions/shuffle}.scala
find math/src/main/scala -name '*.scala' -exec sed -i \
    -e '/^import scala\.collection\.compat\._$/d' \
    -e 's/import scala\.collection\.compat\./import scala.collection./' {} +
%pom_change_dep net.sf.opencsv:opencsv com.opencsv:opencsv:any math
%pom_change_dep org.slf4j:slf4j-api org.slf4j:slf4j-api:2 math

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.scalanlp</groupId>
  <artifactId>scala-breeze-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>macros</module>
    <module>math</module>
  </modules>
</project>
EOF
%mvn_package :scala-breeze-reactor __noinstall

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in macros math; do
    %pom_xpath_remove "pom:dependency[pom:scope='test']" "$module"
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration>
            <recompileMode>all</recompileMode>
            <args>
                <arg>-Ymacro-annotations</arg>
                <arg>-language:_</arg>
            </args>
        </configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE LICENSE.scalaxy

%changelog
%autochangelog
