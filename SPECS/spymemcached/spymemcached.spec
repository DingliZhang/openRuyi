# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The release tag's commit is embedded by the upstream BuildInfo generator.
%global commit 8fe2e33708e2a6e4620a8d7e53a17cb4e7aa2eaf
# HBase and this client use the Metrics 3 JmxReporter from metrics-core.
%global metrics_version 3.2.6

Name:           spymemcached
Version:        2.12.3
Release:        %autorelease
Summary:        Asynchronous Java client for memcached
License:        MIT
URL:            https://github.com/couchbase/spymemcached
VCS:            git:https://github.com/couchbase/spymemcached.git
#!RemoteAsset:  sha256:31f1e804e6cfc58ee71b666684e2521f1cf71ba325652500417db1decb9d7cdc
Source0:        https://codeload.github.com/couchbase/%{name}/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:%{metrics_version})
BuildRequires:  mvn(org.apache.logging.log4j:log4j-1.2-api)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Spymemcached is a non-blocking Java client for memcached with support
for the text and binary protocols, asynchronous operations and custom
transcoders.

%prep
%autosetup
rm lib/*.jar

# Upstream uses Ant to set the release version. The development POM also
# needs the license from LICENSE.txt and the Java source headers.
%pom_xpath_set /pom:project/pom:version %{version}
%pom_xpath_set pom:licenses/pom:license/pom:name MIT
%pom_xpath_set pom:licenses/pom:license/pom:url https://opensource.org/license/mit
%pom_xpath_inject pom:project '<properties><maven.compiler.release>8</maven.compiler.release></properties>'
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_change_dep com.codahale.metrics:metrics-core io.dropwizard.metrics:metrics-core:%{metrics_version}
%pom_change_dep log4j:log4j org.apache.logging.log4j:log4j-1.2-api:any
%pom_change_dep :slf4j-api ::any

# Only the optional Spring factory bean needs Spring Beans.
%pom_remove_dep :spring-beans
rm src/main/java/net/spy/memcached/spring/MemcachedClientFactoryBean.java

# Generate BuildInfo from the tagged archive without a checkout, a
# changelog or host-specific build metadata.
sed -i -e '/^host=/d' -e '/^compiledate=/d' \
    -e 's/^treeversion=.*/treeversion=$version/' -e '/^git log /d' \
    -e 's|^    String cl=.*|    String cl="net/spy/memcached/changelog.txt";|' \
    src/scripts/write-version-info.sh
USER= bash src/scripts/write-version-info.sh target %{version} %{commit}
cp -p target/src/net/spy/memcached/BuildInfo.java src/main/java/net/spy/memcached/
%pom_add_plugin :maven-jar-plugin . '
    <configuration><archive>
      <manifest><mainClass>net.spy.memcached.BuildInfo</mainClass></manifest>
      <manifestEntries>
        <Implementation-Title>java memcached client</Implementation-Title>
        <Implementation-Version>%{version}</Implementation-Version>
      </manifestEntries>
    </archive></configuration>'

%files -f .mfiles
%doc README.markdown
%license LICENSE.txt

%changelog
%autochangelog
