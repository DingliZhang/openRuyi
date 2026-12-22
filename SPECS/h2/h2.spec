# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           h2
Version:        2.6.260
Release:        %autorelease
Summary:        Embedded and server SQL database for Java
License:        MPL-2.0 OR EPL-1.0
URL:            https://h2database.com/
VCS:            git:https://github.com/h2database/h2database.git
#!RemoteAsset:  sha256:0de961372954397e010795dd88a651ef04083c300e07ca4c8115e1508a275f7a
Source0:        https://codeload.github.com/h2database/h2database/tar.gz/refs/tags/version-%{version}#/h2database-version-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(org.apache.lucene:lucene-analysis-common)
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

# Lucene 10 requires Java 21 and exposes records in its search API.
# Compile only the optional full-text adapter at that release and keep
# the database engine compatible with the upstream Java 11 baseline.
rm -r src/java21/precompiled
%pom_xpath_remove 'pom:resource[starts-with(pom:directory,"src/java")]'
%pom_add_plugin :maven-compiler-plugin . '
  <executions>
    <execution>
      <id>default-compile</id>
      <configuration>
        <excludes><exclude>org/h2/fulltext/FullTextLucene.java</exclude></excludes>
      </configuration>
    </execution>
    <execution>
      <id>compile-lucene</id>
      <phase>process-classes</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>21</release>
        <includes><include>org/h2/fulltext/FullTextLucene.java</include></includes>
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
