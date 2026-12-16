# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hsqldb
Version:        2.7.4
Release:        %autorelease
Summary:        HyperSQL relational database engine
License:        BSD-3-Clause
URL:            https://hsqldb.org/
VCS:            git:https://github.com/ryenus/hsqldb.git
#!RemoteAsset:  sha256:e60064ded6948fddd28a8cb366a2bb764ab5a11ab2b04b83852f0263ede0df1d
Source0:        https://codeload.github.com/ryenus/hsqldb/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:a35fed78af44919a72c244db57197bf7883a79d0ba64e521fc1d3312fac092b7
Source1:        https://maven.aliyun.com/repository/central/org/hsqldb/hsqldb/%{version}/hsqldb-%{version}.pom
BuildArch:      noarch

# Supply the missing time table for the OFFSET regression test.
Patch1000:      2000-complete-the-offset-test-fixture.patch

BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.hamcrest:hamcrest)

%description
HyperSQL provides an SQL database engine with a JDBC driver. Applications
can embed the database or access it through a network server.

%prep
%autosetup -p1
# The modular build does not use the bundled Java 8 servlet API.
rm -f lib/*.jar build/gradle/wrapper/*.jar
# Ant fileset patterns are relative. Respect the upstream exclusion of
# the two unused transaction manager mocks in testbase.
sed -i 's|name="/org/hsqldb/testbase/jtm/|name="org/hsqldb/testbase/jtm/|' build/test.xml

# Target the modular release of HyperSQL.
sed -i 's/<javac srcdir=/<javac release="11" srcdir=/g' build/build.xml

%build
ant -f build/build.xml hsqldb sqltool preprocessor
%mvn_artifact %{SOURCE1} lib/hsqldb.jar
%mvn_file :hsqldb hsqldb

%install
%mvn_install

%check
ant -f build/test.xml -Djunit.jar=%{_javadir}/junit.jar make.test.suite
# The test classes share packages with the sealed database jar. Use
# the compiled classes and the original SQL and authentication resources.
java '-Dhsqldb.method_class_names=org.hsqldb.auth.*;org.hsqldb.test.TestStoredProcedure.*' \
    -cp 'test-src:testrun:classes:lib/testsuite.jar:%{_javadir}/junit.jar:%{_javadir}/hamcrest.jar' \
    org.junit.runner.JUnitCore \
    org.hsqldb.jdbc.scripted.TestSelfScriptsTest \
    org.hsqldb.jdbc.scripted.Sql2nnnScriptsTest \
    org.hsqldb.auth.AuthSuite \
    org.hsqldb.server.ServerSuite \
    org.hsqldb.util.preprocessor.PreprocessorSuite

%files -f .mfiles
%doc readme.txt
%license doc-src/hsqldb_lic.txt doc-src/hypersonic_lic.txt

%changelog
%autochangelog
