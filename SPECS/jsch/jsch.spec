# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsch
Version:        2.28.9
Release:        %autorelease
Summary:        Java SSH and SFTP client library
License:        BSD-3-Clause AND ISC
URL:            https://github.com/mwiede/jsch
VCS:            git:https://github.com/mwiede/jsch.git
#!RemoteAsset:  sha256:03c3628f3931fcc8d0dcc3ff4f4cbafa0376edd633d92869c0d2a862e959bd39
Source0:        https://codeload.github.com/mwiede/jsch/tar.gz/refs/tags/jsch-%{version}#/jsch-jsch-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(net.java.dev.jna:jna-jpms)
BuildRequires:  mvn(net.java.dev.jna:jna-platform-jpms)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
JSch implements SSH and SFTP in Java. This maintained fork preserves
the com.jcraft.jsch packages used by existing applications.

%prep
%autosetup -n %{name}-%{name}-%{version}
rm -f .mvn/wrapper/maven-wrapper.jar
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-toolchains-plugin
%pom_remove_plugin :flatten-maven-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :forbiddenapis
%pom_remove_plugin :spdx-maven-plugin
%pom_add_dep org.jspecify:jspecify:any:provided
# SLF4J 1.7 declares an automatic module name. Keep other warnings fatal.
sed -i "s/-Xlint:all,/-Xlint:all,-requires-automatic,/" pom.xml

# Expand the sole templated source from the release version.
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :templating-maven-plugin
sed 's/${versionWithoutMinus}/%{version}/' src/main/java-templates/com/jcraft/jsch/Version.java \
    > src/main/java/com/jcraft/jsch/Version.java

# Pageant FFM uses Windows headers. Keep the upstream JNA connector.
%pom_remove_plugin :windowsapi-maven-plugin
%pom_xpath_remove "pom:execution[pom:id='default-compile-23']"

# Connect to the SSH agent via the JDK's native Unix domain sockets.
%pom_remove_dep :junixsocket-common
rm src/main/java/com/jcraft/jsch/JUnixSocketFactory.java
sed -i '/requires static org.newsclub.net.unix;/d' src/main/java9/module-info.java
sed -i '/^  private static USocketFactory getUSocketFactory()/,/^  }$/c\
  private static USocketFactory getUSocketFactory() throws AgentProxyException {\
    return new UnixDomainSocketFactory();\
  }' src/main/java/com/jcraft/jsch/SSHAgentConnector.java

# Generate the OSGi manifest from the base classes before adding the
# versioned implementations. Bnd 6 treats those as misplaced classes.
%pom_xpath_set "pom:execution[pom:id='bnd-process']/pom:phase" compile
%pom_xpath_inject "pom:execution[starts-with(pom:id, 'default-compile-')]" \
    '<phase>process-classes</phase>'
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-jar-plugin']/pom:configuration/pom:archive" \
    '<manifestEntries><Multi-Release>true</Multi-Release></manifestEntries>'
%mvn_alias com.github.mwiede:jsch com.jcraft:jsch

%files -f .mfiles
%doc Readme.md
%license LICENSE*.txt

%changelog
%autochangelog
