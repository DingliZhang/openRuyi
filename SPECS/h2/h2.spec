# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The upgrade test loads two checksum-pinned historical drivers.
%bcond upgrade_tests 0

Name:           h2
Version:        2.2.224
Release:        %autorelease
Summary:        Embedded and server SQL database for Java
License:        MPL-2.0 OR EPL-1.0
URL:            https://h2database.com/
VCS:            git:https://github.com/h2database/h2database.git
#!RemoteAsset:  sha256:4cb7b40cf3d97ee568a094938d0d03aed8e2e2253e7bbee754e4d9f2732ee26b
Source0:        https://codeload.github.com/h2database/h2database/tar.gz/refs/tags/version-%{version}#/h2database-version-%{version}.tar.gz
Patch0:         postgresql-jdbc.patch
Patch1:         mvstore-version-release.patch
Patch2:         drop-schema-domains.patch
Patch3:         lock-before-drop-all.patch
BuildArch:      noarch
BuildSystem:    maven
# TestMemoryUnmapper starts a JVM with a SecurityManager.
BuildOption(build):  -j -- -Djvm=%{_jvmdir}/java-17-openjdk/bin/java

BuildRequires:  java-17-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.lucene:lucene-analyzers-common)
BuildRequires:  mvn(org.apache.lucene:lucene-core)
BuildRequires:  mvn(org.apache.lucene:lucene-queryparser)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.locationtech.jts:jts-core)
BuildRequires:  mvn(org.openjdk.nashorn:nashorn-core)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.jdbc)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-bom:pom:)
BuildRequires:  mvn(org.postgresql:postgresql)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)

%description
H2 is a relational database engine with a JDBC API, embedded and server
modes, full-text search, spatial data types and a browser-based console.

%prep
%autosetup -p1 -n h2database-version-%{version}
rm -f h2/.mvn/wrapper/maven-wrapper.jar h2/service/wrapper.jar
mv h2/pom.xml h2/src .
# These integrations are loaded on demand, as specified by the OSGi manifest.
%pom_xpath_inject 'pom:project/pom:dependencies/pom:dependency[not(pom:scope)]' '<optional>true</optional>'

# TestTraceSystem needs a silent logger. The SLF4J bindings build uses
# reload4j, whose JDBC tests need H2.
%pom_change_dep :slf4j-nop org.slf4j:slf4j-simple:any:test
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
  <argLine>-Dorg.slf4j.simpleLogger.defaultLogLevel=off -Duser.timezone=UTC -Xmx1g -XX:ActiveProcessorCount=4</argLine>'

# The dynamic SQL function tests discover the upstream test processor by SPI.
%pom_xpath_inject pom:testResource/pom:includes '<include>META-INF/services/javax.annotation.processing.Processor</include>'
%if %{without upgrade_tests}
# TestUpgrade downloads the exact H2 1.2.120 and 1.4.200 binaries from
# Maven Central. Enable it with a populated local repository.
sed -i 's/TestAll.main("ci");/TestAll.main("ci", "-exclude", "org.h2.test.unit.TestUpgrade");/' \
    src/test/org/h2/test/TestAllJunit.java
%endif

# Rebuild the multi-release implementations from their Java sources.
rm -r src/java{9,10,21}/precompiled
%pom_xpath_remove 'pom:resource[starts-with(pom:directory,"src/java")]'
%pom_add_plugin :maven-compiler-plugin . '
  <executions>
    <execution>
      <id>compile-java9</id>
      <phase>process-classes</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>9</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/java9/src</compileSourceRoot>
        </compileSourceRoots>
        <multiReleaseOutput>true</multiReleaseOutput>
      </configuration>
    </execution>
    <execution>
      <id>compile-java10</id>
      <phase>process-classes</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>10</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/java10/src</compileSourceRoot>
        </compileSourceRoots>
        <multiReleaseOutput>true</multiReleaseOutput>
      </configuration>
    </execution>
    <execution>
      <id>compile-java21</id>
      <phase>process-classes</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>21</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/java21/src</compileSourceRoot>
        </compileSourceRoots>
        <multiReleaseOutput>true</multiReleaseOutput>
      </configuration>
    </execution>
  </executions>'
# Keep the upstream OSGi headers and use Maven's build environment metadata.
sed -i -e 's/${version}/%{version}/g' -e '/^Build-Jdk:/d' -e '/^Created-By:/d' src/main/META-INF/MANIFEST.MF
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-jar-plugin"]/pom:configuration/pom:archive' '
  <manifestFile>src/main/META-INF/MANIFEST.MF</manifestFile>'

%files -f .mfiles
%doc README.md h2/MAVEN.md
%license LICENSE.txt

%changelog
%autochangelog
