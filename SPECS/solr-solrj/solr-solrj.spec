# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           solr-solrj
Version:        8.11.4
Release:        %autorelease
Summary:        Apache Solr client library for Java
License:        Apache-2.0
URL:            https://github.com/apache/lucene-solr
VCS:            git:https://github.com/apache/lucene-solr.git
#!RemoteAsset:  sha256:33d7ae7f93c4e0b43a48f1cfd7bfb98a5346a0cde1fa9e2dbf42af8d8d61dc19
Source0:        https://codeload.github.com/apache/lucene-solr/tar.gz/refs/tags/releases/lucene-solr/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:74db7b23f8f9dd9466e9374334820d916b98ca7e8fabfbebe4cac1e9a82290da
Source1:        https://maven.aliyun.com/repository/central/org/apache/solr/solr-parent/%{version}/solr-parent-%{version}.pom
#!RemoteAsset:  sha256:6d3c2c5192c600058a92ecf2dfdbd24e99df48a307df99f9a758b08d8b667357
Source2:        https://maven.aliyun.com/repository/central/org/apache/solr/solr-solrj/%{version}/solr-solrj-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.woodstox:woodstox-core)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-resolver)
BuildRequires:  mvn(io.netty:netty-transport)
BuildRequires:  mvn(io.netty:netty-transport-classes-epoll)
BuildRequires:  mvn(io.netty:netty-transport-native-epoll)
BuildRequires:  mvn(io.netty:netty-transport-native-unix-common)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.httpcomponents:httpmime)
BuildRequires:  mvn(org.apache.lucene:lucene-solr-grandparent:pom:)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper)
BuildRequires:  mvn(org.apache.zookeeper:zookeeper-jute)
BuildRequires:  mvn(org.codehaus.woodstox:stax2-api)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-client)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-common)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-hpack)
BuildRequires:  mvn(org.eclipse.jetty.http2:http2-http-client-transport)
BuildRequires:  mvn(org.eclipse.jetty:jetty-alpn-client)
BuildRequires:  mvn(org.eclipse.jetty:jetty-alpn-java-client)
BuildRequires:  mvn(org.eclipse.jetty:jetty-client)
BuildRequires:  mvn(org.eclipse.jetty:jetty-http)
BuildRequires:  mvn(org.eclipse.jetty:jetty-io)
BuildRequires:  mvn(org.eclipse.jetty:jetty-util)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.xerial.snappy:snappy-java)

%description
SolrJ provides Java clients for querying and indexing data in Solr servers
and SolrCloud clusters over HTTP and HTTP/2.

%prep
%autosetup -n lucene-solr-releases-lucene-solr-%{version}
# Use the published Solr POMs with the matching Lucene grandparent.
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} solr/solrj/pom.xml
%pom_xpath_replace pom:modules '<modules><module>solr/solrj</module></modules>'
%pom_xpath_set pom:parent/pom:relativePath ../../pom.xml solr/solrj
%pom_xpath_inject pom:project '
  <build>
    <sourceDirectory>src/java</sourceDirectory>
    <resources>
      <resource><directory>src/resources</directory></resource>
    </resources>
  </build>' solr/solrj

%files -f .mfiles
%doc solr/README.txt
%license solr/LICENSE.txt solr/NOTICE.txt

%changelog
%autochangelog
