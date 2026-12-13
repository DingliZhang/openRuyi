# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           archunit
Version:        1.4.0
Release:        %autorelease
Summary:        Architecture rules for Java bytecode and JUnit
License:        Apache-2.0
URL:            https://github.com/TNG/ArchUnit
VCS:            git:https://github.com/TNG/ArchUnit.git
#!RemoteAsset:  sha256:a39a44affae62bf62a959ead4a164b417647e0c9a97189271131158de7f36c07
Source0:        https://codeload.github.com/TNG/ArchUnit/tar.gz/refs/tags/v%{version}#/ArchUnit-v%{version}.tar.gz
#!RemoteAsset:  sha256:763b0a29ab25f02e9b48e270c5df6ed203352ed69360bdc1627e1c89ead23499
Source1:        https://maven.aliyun.com/repository/central/com/tngtech/archunit/archunit/%{version}/archunit-%{version}.pom
#!RemoteAsset:  sha256:a01a694d89b281e2350559d4ccf3383a9abe25666428507422622a7e1793a6ea
Source2:        https://maven.aliyun.com/repository/central/com/tngtech/archunit/archunit-junit4/%{version}/archunit-junit4-%{version}.pom
#!RemoteAsset:  sha256:f6c87b2a2c22d6288c42c5872ef30459c3736a75f496e4d4c00a01dd392b4b51
Source3:        https://maven.aliyun.com/repository/central/com/tngtech/archunit/archunit-junit5-api/%{version}/archunit-junit5-api-%{version}.pom
#!RemoteAsset:  sha256:bfe50aae2dca571a1d8cd1e7ee31f39b4d09472683b7eff12653dd0238141e1f
Source4:        https://maven.aliyun.com/repository/central/com/tngtech/archunit/archunit-junit5-engine-api/%{version}/archunit-junit5-engine-api-%{version}.pom
#!RemoteAsset:  sha256:b2e00884eaf28bdce777ca211afbd24968e78b44f666a3ba3d238ca068f88a3c
Source5:        https://maven.aliyun.com/repository/central/com/tngtech/archunit/archunit-junit5-engine/%{version}/archunit-junit5-engine-%{version}.pom
#!RemoteAsset:  sha256:9c92de5417700e6e3541fdbdbcb8880a98c368fa15250dd90df8a5e57b70fd01
Source6:        https://maven.aliyun.com/repository/central/com/tngtech/archunit/archunit-junit5/%{version}/archunit-junit5-%{version}.pom
Patch0:         archunit-jul-tests.patch
Patch1:         archunit-data-provider.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8 -DargLine=-Xmx2g

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.tngtech.java:junit-dataprovider)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.assertj:assertj-guava)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-commons)
BuildRequires:  mvn(org.junit.platform:junit-platform-engine)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-jdk14)

%description
ArchUnit reads Java class files, evaluates dependencies and checks rules
on packages, layers and classes. It includes the JUnit 4 runner and
the JUnit Platform engine.

%prep
%autosetup -n ArchUnit-%{version} -p1
# Combine the six published POMs and the shared source sets from Gradle.
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.tngtech.archunit</groupId>
  <artifactId>archunit-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>archunit</module>
    <module>archunit-junit/junit4</module>
    <module>archunit-junit/junit5/api</module>
    <module>archunit-junit/junit5/engine-api</module>
    <module>archunit-junit/junit5/engine</module>
    <module>archunit-junit/junit5/aggregator</module>
  </modules>
</project>
POM
%mvn_package :archunit-reactor __noinstall
j4=archunit-junit/junit4
j5=archunit-junit/junit5
cp -p %{SOURCE1} archunit/pom.xml
cp -p %{SOURCE2} "$j4/pom.xml"
cp -p %{SOURCE3} "$j5/api/pom.xml"
cp -p %{SOURCE4} "$j5/engine-api/pom.xml"
cp -p %{SOURCE5} "$j5/engine/pom.xml"
# The upstream JUnit 5 aggregator excludes all classes. Its POM pulls
# in the API at compile time and the service provider at runtime.
cp -p %{SOURCE6} "$j5/aggregator/pom.xml"
cp -a archunit-junit/src/api/java/. "$j4/src/main/java/"
cp -a archunit-junit/src/api/java/. "$j5/api/src/main/java/"
cp -a archunit-junit/src/main/java/. "$j4/src/main/java/"
cp -a archunit-junit/src/main/java/. "$j5/engine/src/main/java/"
cp -a archunit-junit/src/test/java/. "$j4/src/test/java/"

# XMvn resolves the Guava JAR under /usr/share/java/guava.
sed -i 's/locationContaining("google")/locationContaining("guava.jar")/' \
    "$j4/src/test/java/com/tngtech/archunit/junit/internal/ClassCacheTest.java"

# Use system ASM and Guava in place of Gradle's embedded copies.
%pom_add_dep org.ow2.asm:asm archunit
%pom_add_dep com.google.guava:guava archunit
%pom_add_dep org.junit.platform:junit-platform-commons "$j5/api"
%pom_add_dep com.tngtech.archunit:archunit:%{version} "$j5/engine-api"
%pom_add_dep com.tngtech.archunit:archunit-junit5-api:%{version}:test "$j5/engine-api"
for mod in archunit "$j4" "$j5/api" "$j5/engine-api" "$j5/engine" "$j5/aggregator"; do
    case "$mod" in
        archunit) suffix="" ;;
        "$j4") suffix=.junit4 ;;
        "$j5/aggregator") suffix=.junit5 ;;
        *) suffix=.junit5.$(basename "$mod" | tr -d '-') ;;
    esac
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin:any "$mod" "
    <configuration><archive><manifestEntries>
      <Automatic-Module-Name>com.tngtech.archunit$suffix</Automatic-Module-Name>
    </manifestEntries></archive></configuration>"
done
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:any archunit '
  <executions>
    <execution>
      <id>java9</id><phase>process-classes</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>9</release>
        <compileSourceRoots><compileSourceRoot>${project.basedir}/src/jdk9main/java</compileSourceRoot></compileSourceRoots>
      </configuration>
    </execution>
    <execution>
      <id>newer-tests</id><phase>process-test-classes</phase>
      <goals><goal>testCompile</goal></goals>
      <configuration>
        <release>16</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/jdk9test/java</compileSourceRoot>
          <compileSourceRoot>${project.basedir}/src/jdk16test/java</compileSourceRoot>
        </compileSourceRoots>
      </configuration>
    </execution>
  </executions>'

# Both JUnit adapters use the core test utilities.
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-jar-plugin"]' '
  <executions><execution><goals><goal>test-jar</goal></goals></execution></executions>' archunit
%mvn_package :archunit:jar:tests: __noinstall
%pom_add_dep junit:junit::test archunit
%pom_add_dep org.junit.vintage:junit-vintage-engine::test archunit "$j4"
for mod in "$j4" "$j5/engine"; do
    %pom_add_dep com.tngtech.archunit:archunit:%{version}:test "$mod" '<type>test-jar</type>'
done
for mod in archunit "$j4" "$j5/engine" "$j5/engine-api"; do
    %pom_add_dep org.assertj:assertj-core::test "$mod"
    %pom_add_dep org.mockito:mockito-core::test "$mod"
    %pom_add_dep org.slf4j:slf4j-jdk14::test "$mod"
done
for mod in archunit "$j4" "$j5/engine"; do
    %pom_add_dep com.tngtech.java:junit-dataprovider::test "$mod"
    %pom_add_dep org.assertj:assertj-guava::test "$mod"
done
for mod in archunit "$j4" "$j5/engine-api" "$j5/engine"; do
    %pom_add_dep org.junit.jupiter:junit-jupiter-api::test "$mod"
    %pom_add_dep org.junit.jupiter:junit-jupiter-engine::test "$mod"
done
%pom_add_dep org.junit.jupiter:junit-jupiter-params::test "$j5/engine"
%pom_add_dep org.mockito:mockito-junit-jupiter::test "$j5/engine"
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin:any "$j5/engine" '
  <configuration><excludeJUnit5Engines>archunit</excludeJUnit5Engines></configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
