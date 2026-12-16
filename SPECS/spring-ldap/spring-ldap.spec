# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           spring-ldap
Version:        2.4.4
Release:        %autorelease
Summary:        Spring support for the Lightweight Directory Access Protocol
License:        Apache-2.0
URL:            https://github.com/spring-projects/spring-ldap
VCS:            git:https://github.com/spring-projects/spring-ldap.git
#!RemoteAsset:  sha256:e21b26493610a8e20d430a10d734117ac8a28332a983fd9a98d5d6cd62b72eb6
Source0:        https://codeload.github.com/spring-projects/spring-ldap/tar.gz/refs/tags/%{version}#/spring-ldap-%{version}.tar.gz
#!RemoteAsset:  sha256:d6922f4869863e49a14de5b93b48340ce584ef889a4817350157b2c6acfa86bf
Source1:        https://maven.aliyun.com/repository/central/org/springframework/ldap/spring-ldap-core/%{version}/spring-ldap-core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

# Select the supported LDAP providers.
Patch0:         2000-select-available-ldap-providers.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  core/pom.xml
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.springframework:spring-beans)
BuildRequires:  mvn(org.springframework:spring-context)
BuildRequires:  mvn(org.springframework:spring-core)
BuildRequires:  mvn(org.springframework:spring-jdbc)
BuildRequires:  mvn(org.springframework:spring-tx)

%description
Spring LDAP provides LDAP templates, query construction, distinguished
name parsing and transaction support for applications using Spring.
This build provides native and Commons Pool 2 pooling, LDAP and JDBC
transaction managers. It omits the old Pool 1 and Hibernate adapters.

%prep
%autosetup -p1
cp -p %{SOURCE1} core/pom.xml
# The Java sources import SLF4J directly. Gradle published it with runtime scope.
%pom_xpath_set "pom:dependency[pom:artifactId='slf4j-api']/pom:scope" compile core
%pom_add_dep org.springframework:spring-context:any:provided core
%pom_add_dep org.springframework:spring-jdbc:any:provided core
%pom_add_dep org.apache.commons:commons-pool2:any:provided core
ldap=core/src/main/java/org/springframework/ldap
rm -r "$ldap/pool"
rm "$ldap/transaction/compensating/manager/ContextSourceAndHibernateTransactionManager.java"

%build -p
java -cp "$(xmvn-resolve net.java.dev.javacc:javacc)" javacc \
    -OUTPUT_DIRECTORY:core/src/main/java/org/springframework/ldap/core \
    core/src/main/javacc/DnParserImpl.jj

%files -f .mfiles
%doc readme.md
%license license.txt notice.txt

%changelog
%autochangelog
