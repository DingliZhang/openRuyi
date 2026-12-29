# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

Name:           httpcomponents-client-4
Version:        4.5.14
Release:        %autorelease
Summary:        HTTP client implementation for Java
License:        Apache-2.0
URL:            https://hc.apache.org/httpcomponents-client-4.5.x/
VCS:            git:https://github.com/apache/httpcomponents-client.git
#!RemoteAsset:  sha256:d88ebf3cff8f370f317ccc3b7ef7571550952a8b8b7cfcc3145e62ed067335ad
Source0:        https://codeload.github.com/apache/httpcomponents-client/tar.gz/refs/tags/rel/v%{version}#/httpcomponents-client-%{version}.tar.gz
#!RemoteAsset:  sha256:a901f87b115c55070c7ee43efff63e20e7b02d30af2443ae292bf1f4e532d3aa
Source1:        https://maven.aliyun.com/repository/central/org/apache/httpcomponents/httpcomponents-parent/11/httpcomponents-parent-11.pom
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
%endif
BuildRequires:  mvn(org.apache:apache:pom:21)
Requires:       mvn(org.apache:apache:pom:21)

%description
Apache HttpClient provides HTTP transport for Java applications.

%package extras
Summary:        Caching, fluent requests and multipart entities for Apache HttpClient

%description extras
The Fluent API simplifies HTTP requests. The MIME module builds multipart
request bodies from files, streams and text. The cache supports in-memory
and file-backed HTTP responses.

%prep
%autosetup -n httpcomponents-client-rel-v%{version}
mkdir parent
cp -p %{SOURCE1} parent/pom.xml
%pom_xpath_inject pom:project/pom:parent '<relativePath/>' parent
%pom_xpath_inject pom:project/pom:parent '<relativePath>parent/pom.xml</relativePath>'
%pom_xpath_inject pom:project/pom:modules '<module>parent</module>'

# Shibboleth uses the file and memory stores. Keep the bootstrap
# independent of the optional Ehcache 2 and Memcached adapters.
%pom_remove_dep :ehcache-core httpclient-cache
%pom_remove_dep :slf4j-jcl httpclient-cache
%pom_remove_dep :spymemcached httpclient-cache
rm -r httpclient-cache/src/main/java/org/apache/http/impl/client/cache/{ehcache,memcached}
%mvn_package :httpclient-cache extras
%pom_disable_module httpclient-win
%pom_disable_module httpclient-osgi
%mvn_package :httpmime extras
%mvn_package :fluent-hc extras

# Skip publishing, site generation and release audits.
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :apache-rat-plugin .
%pom_remove_plugin :apache-rat-plugin parent
%pom_remove_plugin :maven-site-plugin parent
%pom_remove_plugin -r :download-maven-plugin

%build
# Use javac release 8 instead of downloading the Java 7 signature at build time.
%mvn_build -j -f -- -P=-animal-sniffer -Dmaven.compiler.release=8

%install
%mvn_install

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt

%files extras -f .mfiles-extras
%doc README.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
