# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-cats
Version:        2.13.0
Release:        %autorelease
Summary:        Type classes and algebraic structures for Scala
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://typelevel.org/cats/
VCS:            git:https://github.com/typelevel/cats.git
#!RemoteAsset:  sha256:b520ebb4f2b12f17d93a5bd9a12f0253d89438b02798a21b70752f0527f569f3
Source0:        https://codeload.github.com/typelevel/cats/tar.gz/refs/tags/v%{version}#/cats-v%{version}.tar.gz
#!RemoteAsset:  sha256:634bc1a9069def89b48f78bd6d6a7da1f52a938b47b4541fd0b9886c1a37e6ce
Source1:        https://maven.aliyun.com/repository/central/org/typelevel/cats-kernel_2.13/%{version}/cats-kernel_2.13-%{version}.pom
#!RemoteAsset:  sha256:90b691c0c70bb0ed663750a5c7deefd8a6cc3936d261fd79510e26797cc72944
Source2:        https://maven.aliyun.com/repository/central/org/typelevel/algebra_2.13/%{version}/algebra_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Use JDK file operations in the Cats tuple generators.
Patch0:         2000-generate-tuples-with-jdk-files.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)

%description
The Cats kernel defines equality, ordering and other fundamental
type classes. The algebra module builds on these abstractions to provide
groups, rings, fields, lattices and related operations for Scala 2.13.

%prep
%autosetup -n cats-%{version} -p1
cp -p %{SOURCE1} kernel/pom.xml
cp -p %{SOURCE2} algebra-core/pom.xml
cp -a kernel/src/main/scala-2.13+/. kernel/src/main/scala/

cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.typelevel</groupId>
  <artifactId>scala-cats-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>kernel</module>
    <module>algebra-core</module>
  </modules>
</project>
EOF
%mvn_package :scala-cats-reactor __noinstall

# Scala 2.13 provides the unused annotation directly.
sed -i 's/org.typelevel.scalaccompat.annotation.unused/scala.annotation.unused/' \
    kernel/src/main/scala/cats/kernel/instances/MapInstances.scala
%pom_remove_dep org.typelevel:scalac-compat-annotation_2.13 kernel algebra-core
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in kernel algebra-core; do
    %pom_xpath_remove "pom:dependency[pom:scope='test']" "$module"
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration>
            <recompileMode>all</recompileMode>
            <args><arg>-Xsource:3</arg><arg>-Wconf:cat=scala3-migration:warning</arg></args>
        </configuration>
        <executions>
            <execution>
                <phase>compile</phase>
                <goals><goal>compile</goal></goals>
            </execution>
        </executions>'
done

%build -p
mkdir codegen
scalac -d codegen project/KernelBoiler.scala project/AlgebraBoilerplate.scala
scala -cp codegen -e '
  import java.nio.file.Paths
  KernelBoiler.gen(Paths.get("kernel/src/main/scala"))
  AlgebraBoilerplate.gen(Paths.get("algebra-core/src/main/scala"))
'

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
