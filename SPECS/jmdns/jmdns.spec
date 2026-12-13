# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jmdns
Version:        3.6.1
Release:        %autorelease
Summary:        Multicast DNS service discovery for Java
License:        Apache-2.0
URL:            https://jmdns.org/
VCS:            git:https://github.com/jmdns/jmdns.git
#!RemoteAsset:  sha256:93dc62f674ce280b09694da0de81ee982c769f77af62d512b50085c3347b125c
Source0:        https://codeload.github.com/jmdns/jmdns/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
Patch1000:      1000-use-loopback-for-multicast-tests.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.mockito:mockito-inline)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-jdk14)

%description
JmDNS lets Java applications register, discover and resolve services on
a local network using multicast DNS and DNS service discovery.

%prep
%autosetup -p1
%pom_remove_plugin :license-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:executions"
%pom_change_dep ch.qos.logback:logback-classic org.slf4j:slf4j-jdk14
# Keep discovery on loopback, including tests that resolve the local host
# instead of using JmDNS's default network interface.
echo "127.0.0.1 localhost $(uname -n)" > test.hosts
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-surefire-plugin']" '
  <configuration>
    <argLine>-javaagent:%{_javadir}/byte-buddy/byte-buddy-agent.jar -Djava.net.preferIPv4Stack=true -Dnet.mdns.interface=127.0.0.1 -Djdk.net.hosts.file=${project.basedir}/test.hosts</argLine>
  </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE.txt

%changelog
%autochangelog
