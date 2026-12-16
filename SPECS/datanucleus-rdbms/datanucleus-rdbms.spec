# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           datanucleus-rdbms
Version:        6.0.11
Release:        %autorelease
Summary:        Relational database support for DataNucleus
License:        Apache-2.0
URL:            https://www.datanucleus.org/
VCS:            git:https://github.com/datanucleus/datanucleus-rdbms.git
#!RemoteAsset:  sha256:04efd05e0b2b1a68e4bc97ef12e89c01f19e77f030e78430ffa8f68ca7c4746b
Source0:        https://codeload.github.com/datanucleus/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Use the JDBC interfaces available with current database drivers.
Patch0:         2000-use-jdbc-for-oracle-data.patch
# Keep the plugin fallback for pools unavailable in the distribution.
Patch1:         2001-select-available-connection-pools.patch
# Reuse Apache Commons DBCP2 and Pool2 in the default connection pool.
Patch2:         2002-use-system-dbcp2.patch

BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.zaxxer:HikariCP)
BuildRequires:  mvn(org.apache.commons:commons-dbcp2)
BuildRequires:  mvn(org.apache.commons:commons-pool2)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.datanucleus:datanucleus-core)
BuildRequires:  mvn(org.datanucleus:datanucleus-maven-parent:pom:)

%description
This DataNucleus plugin provides relational persistence, SQL queries,
schema management and JDBC connection pooling.

%prep
%autosetup -N -n %{name}-%{name}-%{version}
src=src/main/java/org/datanucleus/store/rdbms
# Normalize CRLF in the Oracle column mappings before patching.
sed -i 's/[[:space:]]*$//' "$src"/mapping/column/Oracle{Blob,Clob,XMLType}ColumnMapping.java
%autopatch -p1

%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_remove_plugin :maven-javadoc-plugin
%pom_change_dep :datanucleus-core ::any:compile
%pom_remove_dep :ojdbc6
%pom_remove_dep :xdb6
%pom_remove_dep :xmlparserv2

# Hive uses HikariCP and Commons DBCP2.
rm "$src"/connectionpool/{BoneCP,C3P0,Tomcat}ConnectionPoolFactory.java
%pom_remove_dep :bonecp
%pom_remove_dep :c3p0
%pom_remove_dep :tomcat-jdbc

# The default pool needs both libraries on the application class path.
rm -r "$src"/datasource/dbcp2
%pom_xpath_remove "pom:dependency[pom:artifactId='commons-dbcp2' or pom:artifactId='commons-pool2']/pom:optional"

%files -f .mfiles
%doc README.md
%license src/main/resources/META-INF/{LICENSE,NOTICE}.txt

%changelog
%autochangelog
