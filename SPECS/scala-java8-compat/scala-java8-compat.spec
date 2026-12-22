# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.12

Name:           scala-java8-compat
Version:        1.0.2
Release:        %autorelease
Summary:        Java 8 interoperability library for Scala 2.12
License:        Apache-2.0
URL:            https://github.com/scala/scala-java8-compat
VCS:            git:https://github.com/scala/scala-java8-compat.git
#!RemoteAsset:  sha256:205475fd400f204c567987588b589e21ac083a78fb442365f67c6ea0e224263c
Source0:        https://codeload.github.com/scala/scala-java8-compat/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:a2f2b9e8566578727f490abc695a89c2df11f1a7380407e6ea28eae8f5299931
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/modules/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12)

%description
This library converts between the Java and Scala representations of
functions, streams, optional values and asynchronous results.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_set "pom:dependency[pom:artifactId='scala-library']/pom:version" 2.12
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Automatic-Module-Name>scala.compat.java8</Automatic-Module-Name>
        <Export-Package>scala.compat.java8.*;version=%{version}</Export-Package>
        <Private-Package>scala.concurrent.java8.*</Private-Package>
      </instructions>
    </configuration>'
cp -a src/main/java-2.13-/. src/main/java/

%build -p
# Run the Scala 2.12 source generators used by build.sbt.
mkdir -p target/{codegen,classes}
scalac-2.12 -d target/codegen project/{CodeGen,WrapFnGen}.scala
scala-2.12 -nc -classpath target/codegen -e '
    import java.nio.file.{Files, Paths}
    Files.write(Paths.get("src/main/scala/FunctionConverters.scala"), WrapFnGen.code.getBytes("UTF-8"))
    CodeGen.create212.foreach { case (name, code) =>
        Files.write(Paths.get("src/main/java/scala/compat/java8", name + ".java"), code.getBytes("UTF-8"))
    }'

# Resolve symbols across both languages. Maven compiles the Java classes.
find src/main/{scala,scala-2.13-,java} -name '*.scala' -o -name '*.java' | LC_ALL=C sort > main.sources
scalac-2.12 -J-Xmx1g -release:8 -encoding UTF-8 -d target/classes @main.sources

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
