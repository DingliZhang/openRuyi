# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mysql-connector-j
Version:        26.10.0
Release:        %autorelease
Summary:        MySQL Connector/J JDBC driver and X DevAPI for Java
License:        GPL-2.0-only WITH Universal-FOSS-exception-1.0
URL:            https://github.com/mysql/mysql-connector-j
VCS:            git:https://github.com/mysql/mysql-connector-j.git
#!RemoteAsset:  sha256:b1e260bae2f7df796a8ea89b2b2c64c5ae60f2590bdd72021308b81d6e113c00
Source0:        https://codeload.github.com/mysql/mysql-connector-j/tar.gz/refs/tags/%{version}#/mysql-connector-j-%{version}.tar.gz
#!RemoteAsset:  sha256:f0e237f555e9b6c313a4d9f5a0c070f0fd2301d785f804330477c8884155f888
Source1:        https://maven.aliyun.com/repository/central/com/mysql/mysql-connector-j/%{version}/mysql-connector-j-%{version}.pom
BuildArch:      noarch

BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(com.mchange:c3p0)
BuildRequires:  mvn(com.oracle.oci.sdk:oci-java-sdk-common)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-api)
BuildRequires:  mvn(io.opentelemetry:opentelemetry-context)
BuildRequires:  mvn(org.javassist:javassist)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Connector/J provides JDBC access to MySQL servers, an X Protocol client,
and integration with c3p0 connection pools. It includes the OCI
authentication plugin for MySQL HeatWave.

%prep
%autosetup -n mysql-connector-j-%{version}

# The upstream Ant build checks for a Java 8 executable. Compile against
# the same Java 8 API using the system compiler instead.
sed -i -e '/<fail message="Java 8 is required for compiling/,/<\/fail>/d' \
    -e 's/<javac sourcepath=""/<javac sourcepath="" release="8"/' build.xml
cp -p %{SOURCE1} pom.xml
# Configuration parsing uses the Jakarta-based OCI SDK.
%pom_change_dep com.oracle.oci.sdk:oci-java-sdk-common ::3

%build
mkdir extra
build-jar-repository -s extra javassist/javassist c3p0/c3p0 slf4j-1/slf4j-api \
    protobuf-java/protobuf-java oci-java-sdk/oci-java-sdk-common \
    opentelemetry-java/opentelemetry-api opentelemetry-java/opentelemetry-context
ant -Dcom.mysql.cj.build.driver.version.snapshot= -Dcom.mysql.cj.build.jdk=%{java_home} -Dcom.mysql.cj.extra.libs="$PWD/extra" build
%mvn_artifact pom.xml build/%{name}-%{version}/%{name}-%{version}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
