# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.13

Name:           scalacheck
Version:        1.18.1
Release:        %autorelease
Summary:        Property-based testing for Scala
License:        BSD-3-Clause
URL:            https://scalacheck.org/
VCS:            git:https://github.com/typelevel/scalacheck.git
#!RemoteAsset:  sha256:efbde7a45a18c3bb57c01317f58d0532b2dbcd71fee0e26027a2fcde9e59dcd9
Source0:        https://codeload.github.com/typelevel/scalacheck/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:1b27fe02f39a3c0182f19fdfdf818560caef2cd119eba9ceb4e72be8df59eae0
Source1:        https://maven.aliyun.com/repository/central/org/scalacheck/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-sbt:test-interface)

%description
ScalaCheck generates inputs for testing properties of Scala programs.
It can shrink failing inputs to simpler examples and runs standalone
or through the SBT test interface.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
# Scala 2.13 includes scala.annotation.nowarn in the standard library.
%pom_remove_dep org.typelevel:scalac-compat-annotation_2.13

%build -p
# Use the upstream generator from build.sbt for tuples and functions.
mkdir -p target/{codegen,generated,classes} src/main/resources/META-INF
cp -p LICENSE src/main/resources/META-INF/
scalac -d target/codegen project/codegen.scala
scala -classpath target/codegen -e '
    for (file <- codegen.genAll)
        java.nio.file.Files.write(java.nio.file.Paths.get("target/generated", file.name), file.code.getBytes("UTF-8"))
'
find core/shared/src/main/{scala,scala-2.13+} core/jvm/src/main/scala target/generated \
    -name '*.scala' | LC_ALL=C sort > main.sources
scalac -J-Xmx1g -release:8 -Xsource:3 -Wconf:cat=scala3-migration:w -encoding UTF-8 -classpath "$(xmvn-resolve org.scala-sbt:test-interface)" \
    -d target/classes @main.sources

%check
cp=$(xmvn-resolve -c org.scala-lang:scala-library org.scala-sbt:test-interface org.apache.commons:commons-lang3)
cp="target/%{artifact}-%{version}.jar:$cp"
mkdir -p target/test-classes
find core/shared/src/test/{scala,scala-2.13+} core/jvm/src/test/scala \
    -name '*.scala' | LC_ALL=C sort > test.sources
scalac -J-Xmx1g -release:8 -Xsource:3 -Wconf:cat=scala3-migration:w -encoding UTF-8 -classpath "$cp" -d target/test-classes @test.sources
# Run each standalone property suite through its upstream main method.
cp="target/test-classes:$cp"
find target/test-classes -name '*$.class' ! -name '*$*$*' | LC_ALL=C sort > suites.list
xargs javap -public < suites.list | \
    sed -n 's/^public final class \([^ ]*\)\$ extends org.scalacheck.Properties .*/\1/p' > suites
for suite in $(cat suites); do
    java -Xmx1g -cp "$cp" "$suite"
done
scala -classpath "$cp" -e 'new org.scalacheck.PropsClass().main(Array.empty)'

%files -f .mfiles
%doc README.markdown
%license LICENSE

%changelog
%autochangelog
