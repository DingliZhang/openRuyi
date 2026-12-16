# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           scala-cats
Version:        2.8.0
Release:        %autorelease
Summary:        Type classes and algebraic structures for Scala
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://typelevel.org/cats/
VCS:            git:https://github.com/typelevel/cats.git
#!RemoteAsset:  sha256:dc0bf4c41f4fa37ea398709b753ab85699fd32e75505e8450ea5a2d618d59caa
Source0:        https://codeload.github.com/typelevel/cats/tar.gz/refs/tags/v%{version}#/cats-v%{version}.tar.gz
#!RemoteAsset:  sha256:c89eb3705dde580c960cb98e7a331b38579a53625bbb4207c0a2a89fb031d184
Source1:        https://maven.aliyun.com/repository/central/org/typelevel/cats-kernel_2.13/%{version}/cats-kernel_2.13-%{version}.pom
#!RemoteAsset:  sha256:22406b87cfb946cd4fd540675f50e5684cb166197a3c88e4c32076a4fb6aa37f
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

scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
for module in kernel algebra-core; do
    %pom_xpath_remove "pom:dependency[pom:scope='test']" "$module"
    %pom_xpath_set "pom:dependency[pom:groupId='org.scala-lang']/pom:version" "$scala_version" "$module"
    %pom_add_plugin net.alchim31.maven:scala-maven-plugin "$module" '
        <configuration><recompileMode>all</recompileMode></configuration>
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
