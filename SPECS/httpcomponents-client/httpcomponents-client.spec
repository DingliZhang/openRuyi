# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           httpcomponents-client
Version:        5.7
Release:        %autorelease
Summary:        Apache HTTP client library for Java
License:        Apache-2.0 AND MPL-2.0
URL:            https://hc.apache.org/httpcomponents-client-5.7.x/
VCS:            git:https://github.com/apache/httpcomponents-client.git
#!RemoteAsset:  sha256:923a837e76d576156835f83aad945117fee2dd3fece333b1d36bc0a1ae81ea6d
Source0:        https://archive.apache.org/dist/httpcomponents/httpclient/source/httpcomponents-client-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -P=-animal-sniffer
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  mvn(com.github.ben-manes.caffeine:caffeine)
BuildRequires:  mvn(io.micrometer:micrometer-core)
BuildRequires:  mvn(io.micrometer:micrometer-observation)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api:4)
BuildRequires:  mvn(net.spy:spymemcached)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-slf4j-impl)
BuildRequires:  mvn(org.ehcache:ehcache)
BuildRequires:  maven-local
BuildRequires:  mvn(com.aayushatharva.brotli4j:brotli4j)
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(org.apache:apache:pom:40)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.httpcomponents:httpcomponents-parent:pom:15)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5)
BuildRequires:  mvn(org.apache.httpcomponents.core5:httpcore5-h2)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache HttpClient 5 provides classic and asynchronous clients for HTTP
requests. It supports connection pooling, authentication, cookie storage,
content compression and HTTP/2.

%prep
%autosetup -c
%pom_xpath_set pom:properties/pom:jakarta.ws.rs.version 4
# The distribution packages the Ehcache API with the implementation.
%pom_change_dep org.ehcache.modules:ehcache-api org.ehcache:ehcache:any httpclient5-cache
%pom_disable_module httpclient5-testing
%pom_remove_dep :opentelemetry-bom
%pom_remove_dep :junit-bom
%pom_xpath_remove "pom:dependency[pom:scope='test']" httpclient5 httpclient5-{cache,fluent,observation,websocket}
%pom_change_dep :conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk:any httpclient5
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" httpclient5
# The official source archive includes the public suffix list for this release.
%pom_remove_plugin :download-maven-plugin httpclient5

%files -f .mfiles
%doc README.md RELEASE_NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
