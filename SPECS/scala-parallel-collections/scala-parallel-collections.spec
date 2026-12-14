# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.13

Name:           scala-parallel-collections
Version:        1.2.0
Release:        %autorelease
Summary:        Parallel collections for Scala
License:        Apache-2.0
URL:            https://github.com/scala/scala-parallel-collections
VCS:            git:https://github.com/scala/scala-parallel-collections.git
#!RemoteAsset:  sha256:c3de71915ff35e48d5ce47c704cc716f56d4cb329b8ecc064b7631b9a9f0f9f5
Source0:        https://codeload.github.com/scala/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:8f32bc145017101431b35d58a4ef37740f4e97d1351272dbb73f682a4f2e4c9e
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/modules/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.scala-sbt:test-interface)
BuildRequires:  mvn(org.scalacheck:scalacheck_2.13)

%description
Scala parallel collections provide parallel implementations of sequences,
sets and maps and conversions to and from standard Scala collections.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
%pom_add_plugin :maven-jar-plugin . '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>scala.collection.parallel</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%build -p
mkdir -p target/classes src/main/resources/META-INF
cp -p LICENSE NOTICE src/main/resources/META-INF/
find core/src/main/scala -name '*.scala' | LC_ALL=C sort > main.sources
scalac -J-Xmx1g -release:8 -encoding UTF-8 -Werror -d target/classes @main.sources

%check
cp=$(xmvn-resolve -c org.scala-lang:scala-library org.scala-lang:scala-reflect junit:junit org.hamcrest:hamcrest \
    javax.xml.bind:jaxb-api org.scala-sbt:test-interface org.scalacheck:scalacheck_2.13)
cp="target/%{artifact}-%{version}.jar:$cp"
mkdir -p target/{macros,junit,scalacheck}
# Scala 2 macros must be compiled before the code using them.
scalac -release:8 -classpath "$cp" -d target/macros testmacros/src/main/scala-2/testutil/ShouldNotTypecheck.scala
find junit/src/test/{scala,scala-2} -name '*.scala' | LC_ALL=C sort > junit.sources
scalac -J-Xmx1g -release:8 -encoding UTF-8 -classpath "target/macros:$cp" -d target/junit @junit.sources
classes=$(cd target/junit && find . \( -name '*Test.class' -o -name '?*Spec.class' \) ! -name '*$*' \
    | sed -e 's|^./||' -e 's|/|.|g' -e 's|\.class$||' | LC_ALL=C sort)
java -XX:ActiveProcessorCount=4 -Xmx2g -cp "target/junit:target/macros:$cp" org.junit.runner.JUnitCore $classes

# Use the property suite and runner parameters from build.sbt.
find scalacheck/src/test/scala -name '*.scala' | LC_ALL=C sort > scalacheck.sources
scalac -J-Xmx1g -release:8 -encoding UTF-8 -classpath "$cp" -d target/scalacheck @scalacheck.sources
java -XX:ActiveProcessorCount=4 -Xmx2g -cp "target/scalacheck:$cp" Test \
    -workers 1 -minSize 0 -maxSize 4000 -minSuccessfulTests 5

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
