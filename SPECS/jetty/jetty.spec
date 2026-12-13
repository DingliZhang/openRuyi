# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jetty
Version:        9.4.58.v20250814
Release:        %autorelease
Summary:        HTTP server and libraries for the Java Servlet API
License:        EPL-1.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:5c744522591f3803293295726aef045d0063de6ece32378f568cb7f0a08cbbfd
Source0:        https://codeload.github.com/jetty/jetty.project/tar.gz/refs/tags/jetty-%{version}#/jetty.project-jetty-%{version}.tar.gz
#!RemoteAsset:  sha256:2ff71bb69655c15257b64a8f60fafa03afdcddc63c427e5cc9bad6f013ae0728
Source1:        https://codeload.github.com/jetty/jetty.toolchain/tar.gz/refs/tags/jetty-artifact-remote-resources-1.2#/jetty.toolchain-jetty-artifact-remote-resources-1.2.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Pci -Dsurefire.rerunFailingTestsCount=0

BuildRequires:  maven-local
BuildRequires:  mvn(com.openpojo:openpojo)
# Jetty 9 implements Servlet 3.1. Servlet 4 adds abstract methods to ServletContext.
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(javax.servlet:javax.servlet-api:3.1.0)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.awaitility:awaitility)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.jetty.toolchain:jetty-perf-helper)
BuildRequires:  mvn(org.eclipse.jetty.toolchain:jetty-test-helper)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-jdk14)

%description
Jetty provides an embeddable HTTP server for Java applications. The
libraries include HTTP parsing, network I/O, security, JMX management,
continuations, JSON utilities and XML configuration.

%package jndi
Summary:        Jetty JNDI naming service
Requires:       %{name} = %{version}-%{release}

%description jndi
Jetty naming contexts and JNDI support for Java components. The provider
is packaged separately because it registers a default initial context.

%package tests
Summary:        Jetty HTTP and server test fixtures
Requires:       %{name} = %{version}-%{release}
Requires:       mvn(org.eclipse.jetty.toolchain:jetty-test-helper)
Requires:       mvn(org.junit.jupiter:junit-jupiter)

%description tests
These fixtures are used by the test suites for other Jetty components.

%prep
%autosetup -n jetty.project-jetty-%{version}
# The Maven Dependency Plugin needs the server and security modules for
# its tests. The Jetty client uses that plugin for its own test setup.
%pom_xpath_remove 'pom:project/pom:modules/pom:module[not(.="jetty-util" or .="jetty-util-ajax" or .="jetty-io" or .="jetty-http" or .="jetty-xml" or .="jetty-jmx" or .="jetty-server" or .="jetty-security" or .="jetty-continuation" or .="jetty-jndi")]'
%pom_xpath_remove 'pom:profile[pom:id="ci"]/pom:modules'
%pom_xpath_remove pom:build/pom:extensions

# These imports manage container tests and session stores outside the
# selected modules. The only JUnit dependency here is junit-jupiter,
# which the project already manages directly.
%pom_remove_dep org.testcontainers:testcontainers-bom
%pom_remove_dep org.infinispan:infinispan-bom
%pom_remove_dep org.junit:junit-bom
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :spotbugs-maven-plugin
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :jetty-version-maven-plugin
%pom_remove_plugin :buildnumber-maven-plugin jetty-util
# The release tarball records the Git commit in the global PAX header.
%pom_xpath_inject pom:project/pom:properties '<buildNumber>8f1440587e9e4ae7db3d74cf205643f3d707148d</buildNumber>'
# Assembly packages the standalone distribution configuration ZIPs.
# Keep resource filtering for the embedded libraries and their tests.
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-assembly-plugin jetty-jndi
# The naming classes use ContextHandler from jetty-server and the servlet
# API. No web application deployment classes are needed.
%pom_change_dep :jetty-webapp org.eclipse.jetty:jetty-server jetty-jndi
%pom_add_dep javax.servlet:javax.servlet-api:3.1.0:provided jetty-jndi
%pom_change_dep :javax.mail.glassfish com.sun.mail:javax.mail jetty-jndi
# The shaded HTTP artifact is a JMH benchmark runner.
%pom_remove_plugin :maven-shade-plugin jetty-http
%pom_xpath_set -- pom:argLine '-Dfile.encoding=UTF-8 -Duser.language=en -Duser.region=US -Xmx1536m -XX:ActiveProcessorCount=4'
%pom_xpath_set pom:LC_ALL C.UTF-8
# XMvn resolves the JUnit JAR from the system repository.
%pom_xpath_set pom:mavenRepoPath %{_javadir} jetty-util
# Use distinct documentation addresses for the two DNS names checked
# by InetAddressSetTest, scoped to the utility module's test JVM.
cat /etc/hosts > jetty-util/test.hosts
cat >> jetty-util/test.hosts <<'EOF'
192.0.2.1 webtide.com
192.0.2.2 www.google.com
EOF
%pom_xpath_inject pom:systemPropertyVariables '
  <jdk.net.hosts.file>${project.basedir}/test.hosts</jdk.net.hosts.file>' jetty-util

# Match the system identifier in configureWithAttr.xml to the bundled DTD.
sed -i 's|http://www.eclipse.org/jetty/configure_9_3.dtd|https://jetty.org/configure_9_3.dtd|' \
    jetty-xml/src/test/java/org/eclipse/jetty/xml/XmlParserTest.java

# Remote Resources depends on Modello, which uses the Dependency Plugin.
# Copy the license bundle from the exact toolchain tag used by Jetty.
%pom_remove_plugin :maven-remote-resources-plugin
resources=jetty-toolchain-jetty-artifact-remote-resources-1.2/jetty-artifact-remote-resources/src/main/resources
tar -xf %{SOURCE1} "$resources"
for module in util util-ajax io http xml jmx server security continuation jndi; do
    dir="jetty-$module/src/main/resources"
    mkdir -p "$dir"
    cp -pr "$resources"/. "$dir/"
done
# Test JARs must not advertise the production OSGi bundles.
%pom_xpath_inject 'pom:execution[pom:id="test-jar"]' '
  <configuration><archive combine.self="override"/></configuration>' jetty-http jetty-server
%mvn_package ':jetty-*:jar:tests:' tests
%mvn_package :jetty-jndi jndi

%files -f .mfiles
%doc README.md VERSION.txt
%license LICENSE NOTICE.txt

%files jndi -f .mfiles-jndi
%license LICENSE NOTICE.txt

%files tests -f .mfiles-tests
%license LICENSE NOTICE.txt

%changelog
%autochangelog
