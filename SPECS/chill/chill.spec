# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           chill
Version:        0.10.0
Release:        %autorelease
Summary:        Kryo serializers for Java and Scala
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/twitter/chill
VCS:            git:https://github.com/twitter/chill.git
#!RemoteAsset:  sha256:13ead8382342a559aebe5d641c68eacf369ffa5cb04b11aa1620010ba9ae3676
Source0:        https://codeload.github.com/twitter/chill/tar.gz/refs/tags/v%{version}#/chill-%{version}.tar.gz
#!RemoteAsset:  sha256:19476965b6e0799fdfdbb8c180a0cdf7ce282aa541d0f846551233b52d0dc971
Source1:        https://maven.aliyun.com/repository/central/com/twitter/chill-java/%{version}/chill-java-%{version}.pom
#!RemoteAsset:  sha256:ab5b53ad83228b914bad4fd18395524dd0d60fc0e2294a9e7082ce7e814791f4
Source2:        https://maven.aliyun.com/repository/central/com/twitter/chill_2.13/%{version}/chill_2.13-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded)
BuildRequires:  mvn(net.alchim31.maven:scala-maven-plugin)
BuildRequires:  mvn(org.apache.geronimo.genesis:genesis-java8-flava:pom:)
BuildRequires:  mvn(org.apache.xbean:xbean-asm9-shaded)
BuildRequires:  mvn(org.apache:apache:pom:18)
BuildRequires:  mvn(org.objenesis:objenesis)
BuildRequires:  mvn(org.scala-lang:scala-compiler)
BuildRequires:  mvn(org.scala-lang:scala-library)
BuildRequires:  mvn(org.scala-lang:scala-reflect)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Chill provides serializers, registrars and reusable Kryo instances for
Java and Scala. The Scala module supports collections, tuples, closures
and other Scala types.

%prep
%autosetup
# Build both artifacts from the same sbt release using its published POMs.
cp -p %{SOURCE1} chill-java/pom.xml
cp -p %{SOURCE2} chill-scala/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.twitter</groupId>
  <artifactId>chill-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>chill-java</module>
    <module>chill-scala</module>
  </modules>
</project>
EOF
%mvn_package :chill-reactor __noinstall
%pom_xpath_remove "pom:dependency[pom:scope='test']" chill-java chill-scala
%pom_add_dep org.objenesis:objenesis:any chill-java chill-scala

# Match the Scala 2.13 source selection in build.sbt.
cp -a chill-scala/src/main/scala-2.13+/. chill-scala/src/main/scala/
scala_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.scala-lang:scala-compiler)')"
%pom_xpath_set "pom:dependency[pom:artifactId='scala-library']/pom:version" "$scala_version" chill-scala
%pom_add_plugin net.alchim31.maven:scala-maven-plugin chill-scala '
    <configuration><recompileMode>all</recompileMode></configuration>
    <executions>
        <execution>
            <phase>compile</phase>
            <goals><goal>compile</goal></goals>
        </execution>
    </executions>'

# Share Spark's ASM namespace for reading current class files.
cleaner=chill-scala/src/main/scala/com/twitter/chill/ClosureCleaner.scala
sed '/^package /,$d' "$cleaner" > LICENSE-ClosureCleaner
sed -i -e 's/org\.apache\.xbean\.asm7/org.apache.xbean.asm9/g' -e 's/ASM7/ASM9/g' "$cleaner"
%pom_change_dep :xbean-asm7-shaded org.apache.xbean:xbean-asm9-shaded:any chill-scala

chmod a-x LICENSE

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE LICENSE-ClosureCleaner

%changelog
%autochangelog
