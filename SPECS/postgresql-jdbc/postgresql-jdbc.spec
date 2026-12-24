# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           postgresql-jdbc
Version:        42.7.15
Release:        %autorelease
Summary:        JDBC driver for PostgreSQL
License:        BSD-2-Clause
URL:            https://jdbc.postgresql.org/
VCS:            git:https://github.com/pgjdbc/pgjdbc.git
#!RemoteAsset:  sha256:18db9910ad516a65ecc6d984881ea28b865cb6f05e2e9d058acff3b31607213f
Source0:        https://codeload.github.com/pgjdbc/pgjdbc/tar.gz/refs/tags/REL%{version}#/pgjdbc-REL%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  pgjdbc/pom.xml
BuildOption(build):  -DskipShadeDependencies=true

BuildRequires:  maven-local
BuildRequires:  mvn(com.ongres.scram:scram-client)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.jdbc)

%description
The PostgreSQL JDBC driver provides access to PostgreSQL databases through
the Java Database Connectivity API. It includes an OSGi data source factory.

%prep
%autosetup -n pgjdbc-REL%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
cd pgjdbc
# Exclude the Windows SSPI implementation.
mkdir windows
mv src/main/java/org/postgresql/sspi/{NTDSAPI,NTDSAPIWrapper,SSPIClient}.java windows/
sed -e 's/%%{org.postgresql:postgresql}/%{version}/g' \
    -e 's/%%{[^}]*}/any/g' reduced-pom.xml > pom.xml
# Generate the driver constants from the tag's version template.
IFS=. read -r major minor patch <<< '%{version}'
sed -e 's|/\*\$version\$\*/|%{version}|' \
    -e 's|/\*\$jdbc.specification.version\$\*/|4.2|' \
    -e "s/ int MAJOR_VERSION = .*/ int MAJOR_VERSION = $major;/" \
    -e "s/ int MINOR_VERSION = .*/ int MINOR_VERSION = $minor;/" \
    -e "s/ int PATCH_VERSION = .*/ int PATCH_VERSION = $patch;/" \
    src/main/version/org/postgresql/util/DriverInfo.java > src/main/java/org/postgresql/util/DriverInfo.java

%pom_remove_dep org.junit:junit-bom
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_add_dep org.checkerframework:checker-qual
%pom_add_dep org.osgi:org.osgi.core:any:provided
%pom_add_dep org.osgi:org.osgi.service.jdbc:any:provided
%pom_xpath_set pom:manifestFile '${project.build.outputDirectory}/META-INF/MANIFEST.MF'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <executions>
    <execution>
      <phase>process-classes</phase>
      <goals><goal>manifest</goal></goals>
    </execution>
  </executions>
  <configuration>
    <instructions>
      <Automatic-Module-Name>org.postgresql.jdbc</Automatic-Module-Name>
      <Multi-Release>true</Multi-Release>
      <Main-Class>org.postgresql.util.PGJDBCMain</Main-Class>
      <Implementation-Title>PostgreSQL JDBC Driver</Implementation-Title>
      <Implementation-Version>%{version}</Implementation-Version>
      <Implementation-Vendor>PostgreSQL Global Development Group</Implementation-Vendor>
      <Implementation-Vendor-Id>org.postgresql</Implementation-Vendor-Id>
      <Specification-Title>JDBC</Specification-Title>
      <Specification-Version>4.2</Specification-Version>
      <Specification-Vendor>Oracle Corporation</Specification-Vendor>
      <Bundle-SymbolicName>org.postgresql.jdbc</Bundle-SymbolicName>
      <Bundle-Activator>org.postgresql.osgi.PGBundleActivator</Bundle-Activator>
      <Export-Package>org.postgresql.*</Export-Package>
      <Import-Package>javax.sql,javax.transaction.xa,javax.naming,com.ongres.*,*;resolution:=optional</Import-Package>
      <Provide-Capability>osgi.service;effective:=active;objectClass=org.osgi.service.jdbc.DataSourceFactory;osgi.jdbc.driver.class=org.postgresql.Driver;osgi.jdbc.driver.name=PostgreSQL JDBC Driver</Provide-Capability>
    </instructions>
  </configuration>'
%mvn_file org.postgresql:postgresql %{name}/postgresql postgresql

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
