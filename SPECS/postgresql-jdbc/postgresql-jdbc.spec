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
BuildOption(build):  -j -- -f pgjdbc/pom.xml -DskipShadeDependencies=true

BuildRequires:  maven-local
BuildRequires:  mvn(com.ongres.scram:scram-client)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.checkerframework:checker-qual)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.mockito:mockito-junit-jupiter)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.jdbc)
BuildRequires:  mvn(uk.org.webcompere:system-stubs-jupiter)
BuildRequires:  postgresql-contrib
BuildRequires:  postgresql-server

%description
The PostgreSQL JDBC driver provides access to PostgreSQL databases through
the Java Database Connectivity API. It includes an OSGi data source factory.

%prep
%autosetup -n pgjdbc-REL%{version}
rm -f gradle/wrapper/gradle-wrapper.jar
cd pgjdbc
cp -a ../testkit/src/main/java/. src/test/java/
cp -a ../pgjdbc-mockito-test/src/test/java/. src/test/java/
# Use the Maven source layout defined by pgjdbc/build.gradle.kts.
# Keep the OSGi sources and the upstream replication tests on Linux.
mkdir windows
mv src/main/java/org/postgresql/sspi/{NTDSAPI,NTDSAPIWrapper,SSPIClient}.java windows/
mv src/test/java/org/postgresql/test/sspi windows/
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

# The upstream SSL tests read ../certdir from the pgjdbc module.
%pom_xpath_set pom:build.properties.relative.path ..
# Load the System Stubs agent at test JVM startup instead of self-attaching.
%pom_xpath_set -- pom:argLine "-Xmx1536m -javaagent:%{_javadir}/byte-buddy/byte-buddy-agent.jar"
%pom_remove_dep org.junit:junit-bom
for dep in org.junit.jupiter:junit-jupiter-api org.junit.jupiter:junit-jupiter-params \
           org.junit.jupiter:junit-jupiter-engine org.junit.platform:junit-platform-launcher \
           org.junit.vintage:junit-vintage-engine; do
    %pom_change_dep "$dep" "$dep:any"
done
%pom_add_dep org.hamcrest:hamcrest:any:test
%pom_add_dep org.mockito:mockito-inline:any:test
%pom_add_dep org.mockito:mockito-junit-jupiter:any:test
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

%build -p
# Run the driver's own suites against a temporary loopback-only cluster.
export PGDATA=$(mktemp -d)
export PGHOST="$PGDATA" PGUSER=postgres PGPORT=$((20000 + RANDOM))
trap 'if [ -f "$PGDATA/postmaster.pid" ]; then pg_ctl -w -m immediate stop; fi; rm -f admin.pass build.local.properties; rm -rf "$PGDATA"' EXIT
set +x
admin_pass=$(od -An -N24 -tx1 /dev/urandom | tr -d ' \n')
echo "$admin_pass" > admin.pass
initdb --no-locale -E UTF8 -U postgres -A scram-sha-256 --pwfile=admin.pass
rm admin.pass
cat > build.local.properties <<PROPERTIES
test.url.PGPORT=$PGPORT
privilegedPassword=$admin_pass
PROPERTIES
set -x
# Use the certificate fixtures and database-specific rules shipped upstream.
# The md5 rule supports both SCRAM users and PasswordUtilTest.mD5.
install -m 0600 certdir/server/{server.crt,server.key,root.crt} "$PGDATA/"
sed -e '/^host .*postgres/s/trust/scram-sha-256/' \
    certdir/server/pg_hba.conf > "$PGDATA/pg_hba.conf"
echo 'host authtest scram all scram-sha-256' >> "$PGDATA/pg_hba.conf"
cat >> "$PGDATA/postgresql.conf" <<CONF
listen_addresses = '127.0.0.1'
unix_socket_directories = '$PGHOST'
port = $PGPORT
ssl = on
ssl_ca_file = 'root.crt'
wal_level = logical
max_prepared_transactions = 20
fsync = off
synchronous_commit = off
CONF
pg_ctl -w -l "$PGDATA/server.log" start || { cat "$PGDATA/server.log"; exit 1; }
psql -v ON_ERROR_STOP=1 -d postgres -c "CREATE ROLE test LOGIN PASSWORD 'test'"
for db in test test_2 hostdb hostssldb hostnossldb certdb hostsslcertdb; do
    createdb -O test "$db"
    psql -v ON_ERROR_STOP=1 -d "$db" -c 'CREATE EXTENSION sslinfo'
done
psql -v ON_ERROR_STOP=1 -d test -c 'CREATE EXTENSION hstore' -c 'CREATE EXTENSION lo'
echo 'enable_ssl_tests=true' > ssltest.local.properties
export DATASOURCE_SSL_CERT="$(cat certdir/goodroot.crt)"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
