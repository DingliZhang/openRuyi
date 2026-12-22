# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           quartz
Version:        2.5.2
Release:        %autorelease
Summary:        Job scheduling library for Java
License:        Apache-2.0
URL:            https://www.quartz-scheduler.org/
VCS:            git:https://github.com/quartz-scheduler/quartz.git
#!RemoteAsset:  sha256:86e863063c78344490fa5a11a961ce1e1aba1e43c69041dfb43232ac14f860b3
Source0:        https://codeload.github.com/quartz-scheduler/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:79a1a0edd3792158668e3ba3cb9fc89655340e703253444a297d9321ef08aa14
Source1:        https://maven.aliyun.com/repository/central/org/quartz-scheduler/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.mchange:c3p0)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Quartz schedules Java jobs using simple intervals, calendars and cron
expressions. Jobs can be stored in memory or persisted in a JDBC database.

%prep
%autosetup
rm gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} pom.xml
mv quartz/src .
# Omit integrations for application servers and drivers whose proprietary
# interfaces or Java EE extensions are unavailable in the distribution.
base=src/main/java/org/quartz
rm "$base"/commonj/WorkManagerThreadExecutor.java \
    "$base"/ee/jmx/jboss/QuartzService{,MBean}.java \
    "$base"/utils/weblogic/WeblogicConnectionProvider.java \
    "$base"/impl/jdbcjobstore/oracle/{OracleDelegate,weblogic/WebLogicOracleDelegate}.java

%pom_remove_dep org.slf4j:slf4j-log4j12
%pom_change_dep org.slf4j:slf4j-api ::2:compile
%pom_change_dep jakarta.xml.bind:jakarta.xml.bind-api ::4:compile
%pom_add_dep jakarta.transaction:jakarta.transaction-api:2:provided
%pom_add_dep jakarta.servlet:jakarta.servlet-api:any:provided
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <Implementation-Title>%{name}</Implementation-Title>
        <Implementation-Version>%{version}</Implementation-Version>
        <Implementation-Vendor-Id>org.quartz-scheduler</Implementation-Vendor-Id>
        <Export-Package>org.quartz.*</Export-Package>
        <Import-Package>*;resolution:=optional</Import-Package>
      </instructions>
    </configuration>'

%files -f .mfiles
%doc readme.adoc
%license LICENSE.txt

%changelog
%autochangelog
