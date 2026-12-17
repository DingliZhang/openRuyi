# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           quartz
Version:        2.4.1
Release:        %autorelease
Summary:        Job scheduling library for Java
License:        Apache-2.0
URL:            https://www.quartz-scheduler.org/
VCS:            git:https://github.com/quartz-scheduler/quartz.git
#!RemoteAsset:  sha256:a758e8d8aa4c40f42cf40a2126b968b91f4f6bd2ca72d5001e8d51709b5f136b
Source0:        https://codeload.github.com/quartz-scheduler/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:6094374906f15b11e7cc5dce13ea3e15179ef572108a296cf3296a5a7fee54e5
Source1:        https://maven.aliyun.com/repository/central/org/quartz-scheduler/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.mchange:c3p0)
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.transaction:javax.transaction-api)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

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

# Match the Java API used by the javax-based Quartz release line.
%pom_remove_dep org.slf4j:slf4j-log4j12
%pom_xpath_remove "pom:dependency[pom:artifactId='slf4j-api']/pom:scope"
%pom_change_dep javax.xml:jaxb-api javax.xml.bind:jaxb-api:any
%pom_add_dep javax.transaction:javax.transaction-api:any:provided
%pom_add_dep javax.servlet:javax.servlet-api:any:provided

# Reproduce the Gradle resource expansion and OSGi manifest.
sed -i 's/[$]fullname/quartz-scheduler/; s/[$]name/%{name}/; s/[$]version/%{version}/' \
    src/main/resources/org/quartz/core/quartz-build.properties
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
