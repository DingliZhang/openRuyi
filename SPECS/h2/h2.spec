# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           h2
Version:        2.2.224
Release:        %autorelease
Summary:        Embedded and server SQL database for Java
License:        MPL-2.0 OR EPL-1.0
URL:            https://h2database.com/
VCS:            git:https://github.com/h2database/h2database.git
#!RemoteAsset:  sha256:4cb7b40cf3d97ee568a094938d0d03aed8e2e2253e7bbee754e4d9f2732ee26b
Source0:        https://codeload.github.com/h2database/h2database/tar.gz/refs/tags/version-%{version}#/h2database-version-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.lucene:lucene-analyzers-common)
BuildRequires:  mvn(org.apache.lucene:lucene-core)
BuildRequires:  mvn(org.apache.lucene:lucene-queryparser)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.locationtech.jts:jts-core)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.jdbc)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-bom:pom:)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%patchlist
# Support pgjdbc startup and metadata probes in PostgreSQL mode.
2000-postgresql-jdbc.patch
# Backport https://github.com/h2database/h2database/commit/6788830af05ef2e47d36c07b29bf1a72b1dab87e
1000-mvstore-version-release.patch
# Cascade domain removal before invalidating the containing schema.
2001-drop-schema-domains.patch
# Lock tables before DROP ALL OBJECTS removes persistent maps.
2002-lock-before-drop-all.patch

%description
H2 is a relational database engine with a JDBC API, embedded and server
modes, full-text search, spatial data types and a browser-based console.

%prep
%autosetup -p1 -n h2database-version-%{version}
rm -f h2/.mvn/wrapper/maven-wrapper.jar h2/service/wrapper.jar
mv h2/pom.xml h2/src .
# These integrations are loaded on demand, as specified by the OSGi manifest.
%pom_xpath_inject 'pom:project/pom:dependencies/pom:dependency[not(pom:scope)]' '<optional>true</optional>'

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
