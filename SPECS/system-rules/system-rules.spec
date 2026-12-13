# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           system-rules
Version:        1.19.0
Release:        %autorelease
Summary:        JUnit rules for testing code that uses java.lang.System
License:        CPL-1.0
URL:            https://github.com/stefanbirkner/system-rules
#!RemoteAsset:  sha256:09c39af89b4ffb2cdd50bbfc6d89472efc985538ab1762f4d1e4f7725010bc56
Source0:        https://codeload.github.com/stefanbirkner/system-rules/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{name}-%{version}.tar.gz
Patch2000:      2000-use-junit-assertThrows.patch
# Drop overrides and their tests for the five methods removed by JDK 11.
# InetAddress is sealed on JDK 21, so use a real loopback address.
Patch2001:      2001-target-jdk-security-manager-api.patch
BuildArch:      noarch
BuildSystem:    maven
# Only the tests for System.exit and security managers need the pre-JDK 24 VM.
BuildOption(build):  -j -- -Dmaven.compiler.release=11 -Dproject.build.sourceEncoding=UTF-8 -Djvm=%{_jvmdir}/java-21-openjdk/bin/java

BuildRequires:  maven-local
BuildRequires:  java-21-openjdk-headless
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
System Rules provides JUnit rules that manage standard streams, system
properties, environment variables and exit codes during tests.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1
%pom_remove_parent
%pom_xpath_inject pom:project "<groupId>com.github.stefanbirkner</groupId>"
%pom_remove_plugin :animal-sniffer-maven-plugin
%pom_remove_dep :fishbowl
%pom_change_dep junit:junit-dep junit:junit
for dep in junit commons-io assertj-core mockito-core; do
    %pom_xpath_set "pom:dependencies/pom:dependency[pom:artifactId='$dep']/pom:version" any
done
# Surefire 3 replaced upstream forkMode=always with reuseForks=false.
# The stream tests change process-wide properties including line.separator.
%pom_xpath_replace pom:build/pom:plugins/pom:plugin/pom:configuration/pom:forkMode "<reuseForks>false</reuseForks>"
%pom_xpath_inject -- 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '<argLine>-Djava.security.manager=allow --add-opens=java.base/java.util=ALL-UNNAMED</argLine>'
%pom_xpath_inject 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-surefire-plugin"]' '
    <dependencies>
      <dependency>
        <groupId>org.apache.maven.surefire</groupId>
        <artifactId>surefire-junit4</artifactId>
        <version>SYSTEM</version>
      </dependency>
    </dependencies>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
