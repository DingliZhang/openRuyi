# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           solr-solrj
Version:        10.1.0
Release:        %autorelease
Summary:        Apache Solr Java client and request API
License:        Apache-2.0
URL:            https://solr.apache.org/
VCS:            git:https://github.com/apache/solr.git
#!RemoteAsset:  sha256:3172bf6cce65ed8cac5a928cb390239e8b8a9306d5aeeee2831753dd12c825e7
Source0:        https://codeload.github.com/apache/solr/tar.gz/refs/tags/releases/solr/%{version}#/solr-%{version}.tar.gz
#!RemoteAsset:  sha256:973bb8559f7dd96f87822ae5a78e86163e2bc39147adb6889ea234838db3d795
Source1:        https://maven.aliyun.com/repository/central/org/apache/solr/solr-api/%{version}/solr-api-%{version}.pom
#!RemoteAsset:  sha256:7faea507f857494c38d80b2c47732727ff2a0677ecfd80e8faad0991d9b1a125
Source2:        https://maven.aliyun.com/repository/central/org/apache/solr/solr-solrj/%{version}/solr-solrj-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=21

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.github.stephenc.jcip:jcip-annotations)
BuildRequires:  mvn(io.swagger.core.v3:swagger-annotations)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api:4)
BuildRequires:  mvn(org.semver4j:semver4j)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j:2)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
SolrJ provides Java clients for querying and updating Solr collections.
The JDK HTTP transport is included in the client library.

%prep
%autosetup -n solr-releases-solr-%{version}
cp -p %{SOURCE1} solr/api/pom.xml
cp -p %{SOURCE2} solr/solrj/pom.xml
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.solr</groupId>
  <artifactId>solr-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>solr/api</module>
    <module>solr/solrj</module>
  </modules>
</project>
EOF
%mvn_package :solr-reactor __noinstall

# Build the Gradle production source sets with the published POMs.
for mod in solr/api solr/solrj; do
    %pom_xpath_inject pom:project '
      <build>
        <sourceDirectory>src/java</sourceDirectory>
        <resources><resource><directory>src/resources</directory></resource></resources>
      </build>' "$mod"
    %pom_xpath_set "pom:dependency/pom:scope[.='runtime']" compile "$mod"
    %pom_change_dep org.slf4j:slf4j-api ::2 "$mod"
done
%pom_change_dep org.slf4j:jcl-over-slf4j ::2 solr/solrj
%pom_change_dep :swagger-annotations-jakarta :swagger-annotations:any solr/api
%pom_change_dep jakarta.ws.rs:jakarta.ws.rs-api ::4 solr/api
%pom_add_dep com.github.stephenc.jcip:jcip-annotations:any:provided solr/solrj

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
