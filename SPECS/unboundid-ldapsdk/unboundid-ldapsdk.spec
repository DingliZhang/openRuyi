# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit 1656aafa77256946fe53ed8d1ae591b368ea3220

# These TLS tests connect to public servers.
%bcond network_tests 0

Name:           unboundid-ldapsdk
Version:        7.0.7
Release:        %autorelease
Summary:        Java client and in-memory server for LDAP
License:        Apache-2.0
URL:            https://github.com/pingidentity/ldapsdk
VCS:            git:https://github.com/pingidentity/ldapsdk.git
#!RemoteAsset:  sha256:10b7150bcb531c6c5c64a609ca1ee9fda97c358524c07ea7a1cea061a3cce30b
Source0:        https://codeload.github.com/pingidentity/ldapsdk/tar.gz/refs/tags/%{version}#/ldapsdk-%{version}.tar.gz
Patch2000:      2000-expose-ant-generators-for-maven.patch
Patch2001:      2001-supply-eof-to-noninteractive-tests.patch
Patch2002:      2002-close-connection-internals-once.patch
Patch2003:      2003-finish-logging-on-the-unbinding-thread.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-testng)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.testng:testng)

%description
The UnboundID LDAP SDK supports directory operations, LDAP connection
pooling and LDIF processing. It includes an in-memory directory server.

%prep
%autosetup -n ldapsdk-%{version} -p1
# Use the distribution Ant and TestNG in place of the bundled tools.
rm -rf ext
# Use the public listener API and the single-threaded test attribute in TestNG 7.
sed -i -e 's/org.testng.internal.IConfigurationListener/org.testng.IConfigurationListener/' \
    -e 's/testMethod.getMethod()/testMethod.getConstructorOrMethod().getMethod()/' \
    tests/unit/src/com/unboundid/test/LDAPSDKTestListener.java
find tests/unit/src -name '*TestCase.java' -exec sed -i \
    's/@Test(sequential=true)/@Test(singleThreaded=true)/' {} +
# The 7.0.x API snapshots include a synthetic JaCoCo field in interfaces.
# Compare the released public API without coverage instrumentation.
sed -i '/ field public static final boolean\[\] \$jacocoData$/d' resource/public-api-7.0.*.txt
# The original peer chain accessor was removed from the JDK implementation.
sed -i 's/getPeerCertificateChain()/getPeerCertificates()/g' \
    tests/unit/src/com/unboundid/ldap/listener/InMemoryDirectoryServerTestCase.java
sed -i 's/@Test(dataProvider = "testServers")/@Test(dataProvider = "testServers", groups = "network")/' \
    tests/unit/src/com/unboundid/util/ssl/JVMDefaultTrustManagerTestCase.java
sed -e 's/${MMP}/%{version}/g' \
    -e 's|${LDAP_SDK_HOME_URL}|%{url}|g' \
    -e 's|${LDAP_SDK_DOCS_BASE_URL}|https://docs.ldap.com/ldap-sdk/docs/|g' \
    resource/unboundid-ldapsdk.pom > pom.xml
%pom_xpath_inject pom:project '
  <build>
    <sourceDirectory>src</sourceDirectory>
    <testSourceDirectory>tests/unit/src</testSourceDirectory>
    <resources>
      <resource><directory>messages</directory><includes><include>*.properties</include></includes></resource>
      <resource><directory>resource</directory><includes><include>standard-schema.ldif</include></includes><targetPath>com/unboundid/ldap/sdk/schema</targetPath></resource>
      <resource><directory>resource</directory><includes><include>oid-registry.json</include></includes><targetPath>com/unboundid/util</targetPath></resource>
      <resource><directory>dist-root</directory><includes><include>LICENSE*.txt</include></includes></resource>
    </resources>
  </build>'
# Surefire checks the TestNG version when choosing its provider.
testng_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.testng:testng)')"
%pom_add_dep "org.testng:testng:$testng_version:test"
# Keep generated message classes separate from the sources checked by the
# upstream Javadoc and source format tests, as in the Ant build.
%pom_add_plugin org.codehaus.mojo:build-helper-maven-plugin . '
  <executions><execution>
    <id>messages</id><phase>generate-sources</phase>
    <goals><goal>add-source</goal></goals>
    <configuration><sources><source>gen-src/messages</source></sources></configuration>
  </execution></executions>'
%pom_add_plugin :maven-jar-plugin . '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
%pom_add_plugin :maven-antrun-plugin . '
  <executions><execution><id>native-image-resources</id>
    <phase>process-classes</phase>
    <goals><goal>run</goal></goals>
    <configuration><target>
      <exec executable="ant" failonerror="true">
        <arg value="-Dclasses.dir=${project.build.outputDirectory}"/>
        <arg value="-Dgvmnir.output.dir=${project.build.outputDirectory}/META-INF"/>
        <arg value="generate-graalvm-native-image-resource-config-json"/>
      </exec>
    </target></configuration>
  </execution></executions>'
%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <systemPropertyVariables>
      <ds.basedn>dc=example,dc=com</ds.basedn>
      <ds.binddn>cn=Directory Manager</ds.binddn>
      <ds.bindpw>password</ds.bindpw>
      <jdk.net.hosts.file>${project.build.directory}/hosts</jdk.net.hosts.file>
      <com.unboundid.ldap.sdk.RunningUnitTests>true</com.unboundid.ldap.sdk.RunningUnitTests>
      <unit.resource.dir>${project.basedir}/tests/unit/resource</unit.resource.dir>
      <java.io.tmpdir>${project.build.directory}/test-tmp</java.io.tmpdir>
    </systemPropertyVariables>
  </configuration>'

%if %{without network_tests}
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' \
    '<excludedGroups>network</excludedGroups>'
%else
%pom_xpath_remove 'pom:systemPropertyVariables/pom:jdk.net.hosts.file'
%endif

%build -p
%ant -Drepository-info.type=git -Drepository-info.url=%{url}.git \
    -Drepository-info.path=%{version} -Drepository-info.revision=%{commit} \
    -Drepository-info.revision-number=-1 generate-messages generate-manifest
# Match the Ant tree expected by the API and OID registry tests.
mkdir -p target/test-tmp build/test build/graalvmnativeimageresources
ln -s ../target/classes build/classes
# Exercise the positive and negative DNS cases without external lookups.
cat /etc/hosts > target/hosts
cat >> target/hosts <<'EOF'
192.0.2.1 www.pingidentity.com www.pingidentity.com. WWW.PingIdentity.com
192.0.2.2 www.github.com
EOF

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
