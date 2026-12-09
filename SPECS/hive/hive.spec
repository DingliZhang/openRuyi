# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hive_home    %{_libexecdir}/hive
%global java_home    %{_libdir}/jvm/java-25-openjdk

Name:           hive
Version:        4.2.1
Release:        %autorelease
Summary:        SQL data warehouse for distributed storage
License:        Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://hive.apache.org/
VCS:            git:https://github.com/apache/hive.git
#!RemoteAsset:  sha256:cdf0bf8e8c9ac056d18d6bd30e90610ce5b46d94a1a82f95061e1bb6e3434471
Source0:        https://archive.apache.org/dist/hive/hive-%{version}/apache-hive-%{version}-src.tar.gz

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:23)
BuildRequires:  mvn(org.apache.hadoop:hadoop-client-api)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.apache.hbase:hbase-client)
BuildRequires:  mvn(org.apache.iceberg:iceberg-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.tez:tez-api)
BuildRequires:  mvn(org.apache.tez:tez-runtime-library)
BuildRequires:  mvn(org.apache.thrift:libthrift)

Requires:       hadoop
Requires:       java-25-openjdk-headless

%description
Apache Hive provides SQL access to data stored in distributed systems.
It includes the metastore, HiveServer2, and the Beeline command line client.

%prep
%autosetup -n apache-hive-%{version}-src

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -- -Pdist

%install
%mvn_install

distribution=packaging/target/apache-hive-%{version}-bin/apache-hive-%{version}-bin
install -d %{buildroot}%{hive_home} %{buildroot}%{_sysconfdir}/hive %{buildroot}%{_bindir}
cp -a "$distribution/bin" "$distribution/lib" "$distribution/scripts" %{buildroot}%{hive_home}/
cp -a "$distribution/conf/." %{buildroot}%{_sysconfdir}/hive/
ln -rs %{buildroot}%{_sysconfdir}/hive %{buildroot}%{hive_home}/conf
find %{buildroot}%{hive_home} %{buildroot}%{_sysconfdir}/hive \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hive_home}/lib

for command in hive beeline schematool; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
export HADOOP_HOME=\${HADOOP_HOME:-%{_libexecdir}/hadoop}
exec %{hive_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
"$PWD/packaging/target/apache-hive-%{version}-bin/apache-hive-%{version}-bin/bin/beeline" --help > beeline-help.txt 2>&1
grep -F "Usage: beeline" beeline-help.txt

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE
%config(noreplace) %{_sysconfdir}/hive/
%{_bindir}/hive
%{_bindir}/beeline
%{_bindir}/schematool
%{hive_home}/

%changelog
%autochangelog
