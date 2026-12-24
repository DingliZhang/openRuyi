# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mariadb-java-client
Version:        4.0.0
Release:        %autorelease
Summary:        JDBC driver for MariaDB and MySQL
License:        LGPL-2.1-or-later AND CC0-1.0
URL:            https://mariadb.com/docs/connectors/mariadb-connector-j
VCS:            git:https://github.com/mariadb-corporation/mariadb-connector-j.git
#!RemoteAsset:  sha256:9a554d6ffde148a81243297181672d55185cd52e937b72095e01a4aeacf95dd3
Source0:        https://codeload.github.com/mariadb-corporation/mariadb-connector-j/tar.gz/refs/tags/%{version}#/mariadb-connector-j-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
MariaDB Connector/J provides JDBC access to MariaDB and MySQL databases.
The driver includes connection pooling, data sources and XA transactions.

%prep
%autosetup -n mariadb-connector-j-%{version}
rm .github/native-image-test/NativeImageTest.class

%pom_change_dep org.slf4j:slf4j-api ::2

# Skip the upstream test and benchmark dependencies.
%pom_remove_dep :junit-bom
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:profile[pom:id='bench']"
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :spotless-maven-plugin

# The release build signs, publishes and annotates an SBOM with Groovy.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :cyclonedx-maven-plugin
%pom_remove_plugin :gmavenplus-plugin

%files -f .mfiles
%doc README.md
%license LICENSE
%license src/main/java/org/mariadb/jdbc/plugin/authentication/standard/ed25519/README

%changelog
%autochangelog
