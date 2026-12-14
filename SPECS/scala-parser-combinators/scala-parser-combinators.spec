# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact %{name}_2.13

Name:           scala-parser-combinators
Version:        2.4.0
Release:        %autorelease
Summary:        Combinator library for building parsers in Scala
License:        Apache-2.0
URL:            https://github.com/scala/scala-parser-combinators
VCS:            git:https://github.com/scala/scala-parser-combinators.git
#!RemoteAsset:  sha256:7d0bdc4e13f3e8d0ad3e0dba33408e59b8e5b288aec6b6e28a37ed21144bf41e
Source0:        https://codeload.github.com/scala/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
# The SBT build publishes the POM for each Scala binary interface.
#!RemoteAsset:  sha256:689b457b007c67d03d9f2e1f3adc6026ed53a38ffa085481111057f6f9293ff5
Source1:        https://maven.aliyun.com/repository/central/org/scala-lang/modules/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)

%description
Scala parser combinators provide small parsers that can be combined to
recognize and process structured text, tokens and regular expressions.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Automatic-Module-Name>scala.util.parsing</Automatic-Module-Name>
        <Export-Package>scala.util.parsing.*;version=%{version}</Export-Package>
      </instructions>
    </configuration>'

# Run the JUnit tests directly with Surefire, including issue-numbered cases.
%pom_remove_dep com.github.sbt:junit-interface
%pom_add_plugin :maven-surefire-plugin . '
    <configuration>
      <includes><include>**/*.class</include></includes>
    </configuration>'

%build -p
mkdir -p target/{classes,test-classes}
find shared/src/main/{scala,scala-2.13+} jvm/src/main/scala -name '*.scala' | LC_ALL=C sort > main.sources
scalac -J-Xmx1g -release:8 -encoding UTF-8 -d target/classes @main.sources
mkdir -p src/main/resources/META-INF
cp -p LICENSE NOTICE src/main/resources/META-INF/
find shared/src/test/scala -name '*.scala' | LC_ALL=C sort > test.sources
testcp=$(xmvn-resolve -c junit:junit org.hamcrest:hamcrest)
scalac -J-Xmx1g -release:8 -encoding UTF-8 -classpath "target/classes:$testcp" -d target/test-classes @test.sources

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
