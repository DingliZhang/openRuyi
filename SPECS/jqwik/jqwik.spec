# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jqwik
Version:        1.8.3
Release:        %autorelease
Summary:        Property-based testing engine for the JUnit platform
License:        EPL-2.0
URL:            https://jqwik.net/
VCS:            git:https://github.com/jqwik-team/jqwik.git
#!RemoteAsset:  sha256:1acb5ff94f8ef089eb815679710fb03f8e220a2131e7f1fbaf3fde6e3d919807
Source0:        https://codeload.github.com/jqwik-team/jqwik/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:57c8805c7dbb67fbaa5f1cd247cc09feb2c262309189c2ff23d6bfb431686f39
Source1:        https://maven.aliyun.com/repository/central/net/jqwik/jqwik-api/%{version}/jqwik-api-%{version}.pom
#!RemoteAsset:  sha256:ad1c69010874587034b2318b6dcd051d337423f4d582e5c5b87460a88a460e69
Source2:        https://maven.aliyun.com/repository/central/net/jqwik/jqwik-testing/%{version}/jqwik-testing-%{version}.pom
#!RemoteAsset:  sha256:05ec2f81741736a5805f4623b5aec05c64e1d08e5740e8aaf8e070f1928c6b34
Source3:        https://maven.aliyun.com/repository/central/net/jqwik/jqwik-engine/%{version}/jqwik-engine-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dmaven.compiler.parameters=true -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.tngtech.archunit:archunit-junit5-api)
BuildRequires:  mvn(com.tngtech.archunit:archunit-junit5-engine)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-commons)
BuildRequires:  mvn(org.junit.platform:junit-platform-engine)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.platform:junit-platform-testkit)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.opentest4j:opentest4j)
BuildRequires:  mvn(uk.org.webcompere:system-stubs-core)

%description
jqwik generates input values for properties and shrinks failing examples.
It supplies an API and a test engine for the JUnit platform.

%package testing
Summary:        Support for testing jqwik extensions

%description testing
Test utilities and assertions used to check jqwik generators and extensions.

%prep
%autosetup
# Assemble the Gradle source sets with the upstream publication POMs.
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>net.jqwik</groupId>
  <artifactId>jqwik-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>api</module>
    <module>testing</module>
    <module>engine</module>
  </modules>
</project>
POM
cp -p %{SOURCE1} api/pom.xml
cp -p %{SOURCE2} testing/pom.xml
cp -p %{SOURCE3} engine/pom.xml
%mvn_package :jqwik-reactor __noinstall
%mvn_package :jqwik-testing testing
for part in api testing engine; do
    %pom_add_dep com.google.code.findbugs:jsr305:any:provided "$part"
    %pom_add_dep org.jspecify:jspecify:any:provided "$part"
done
%pom_change_dep :mockito-core org.mockito:mockito-core:any:compile testing
%pom_change_dep :assertj-core org.assertj:assertj-core:any:compile testing
%pom_change_dep :junit-platform-engine org.junit.platform:junit-platform-engine:any:compile engine
%pom_add_dep net.jqwik:jqwik-testing:%{version}:test engine
%pom_add_dep org.mockito:mockito-core:any:test engine
%pom_add_dep org.assertj:assertj-core:any:test engine
%pom_add_dep org.junit.platform:junit-platform-launcher:any:test engine
%pom_add_dep org.junit.platform:junit-platform-testkit:any:test engine
%pom_add_dep org.junit.jupiter:junit-jupiter:any:test engine
%pom_add_dep com.tngtech.archunit:archunit-junit5-api:any:test engine
%pom_add_dep com.tngtech.archunit:archunit-junit5-engine:any:test engine
%pom_add_dep uk.org.webcompere:system-stubs-core:any:test engine
# System Stubs provides the same normalized stdout capture used by these tests.
sed -i -e 's/com.github.stefanbirkner.systemlambda.\*/uk.org.webcompere.systemstubs.SystemStubs/' \
    -e 's/SystemLambda\.tapSystemOutNormalized/SystemStubs.tapSystemOutNormalized/g' \
    engine/src/test/java/net/jqwik/engine/execution/reporting/ResolveReporterHookTests.java
# Match the test names selected by the engine Gradle project.
%pom_add_plugin :maven-surefire-plugin engine '
  <configuration>
    <includes>
      <include>net/**/*Properties.java</include>
      <include>net/**/*Example.java</include>
      <include>net/**/*Examples.java</include>
      <include>net/**/*Test.java</include>
      <include>net/**/*Tests.java</include>
    </includes>
  </configuration>'

%build -a
modules=$(build-classpath junit5/junit-platform-commons junit5/junit-platform-engine \
    apiguardian-api/apiguardian-api opentest4j/opentest4j)
for part in api testing engine; do
    file="$part/target/jqwik-$part-%{version}.jar"
    javac --release 9 --module-path "$modules" --patch-module net.jqwik.$part="$part/target/classes" \
        -d "$part/target/module" "$part/src/main/module/module-info.java"
    jar --update --file "$file" -C "$part/target/module" module-info.class
    modules="$modules:$file"
done

%files -f .mfiles
%doc README.md
%license LICENSE.md

%files testing -f .mfiles-testing
%license LICENSE.md

%changelog
%autochangelog
