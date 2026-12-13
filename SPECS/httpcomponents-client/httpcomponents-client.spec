# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           httpcomponents-client
Version:        4.5.14
Release:        %autorelease
Summary:        Apache HttpClient extensions for Java
License:        Apache-2.0
URL:            https://hc.apache.org/httpcomponents-client-4.5.x/
VCS:            git:https://github.com/apache/httpcomponents-client.git
#!RemoteAsset:  sha256:d88ebf3cff8f370f317ccc3b7ef7571550952a8b8b7cfcc3145e62ed067335ad
Source0:        https://codeload.github.com/apache/httpcomponents-client/tar.gz/refs/tags/rel/v%{version}#/httpcomponents-client-%{version}.tar.gz
#!RemoteAsset:  sha256:a901f87b115c55070c7ee43efff63e20e7b02d30af2443ae292bf1f4e532d3aa
Source1:        https://maven.aliyun.com/repository/central/org/apache/httpcomponents/httpcomponents-parent/11/httpcomponents-parent-11.pom
BuildArch:      noarch
BuildSystem:    maven
# Use javac release 8 instead of downloading the Java 7 signature at build time.
BuildOption(build):  -j -- -P=-animal-sniffer -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache:apache:pom:21)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
Additional HTTP client modules for Java applications.

%package extras
Summary:        Fluent requests and multipart entities for Apache HttpClient

%description extras
The Fluent API simplifies HTTP requests. The MIME module builds multipart
request bodies from files, streams and text.

%prep
%autosetup -n httpcomponents-client-rel-v%{version}
mkdir parent
cp -p %{SOURCE1} parent/pom.xml
%pom_xpath_inject pom:project/pom:parent '<relativePath/>' parent
%pom_xpath_inject pom:project/pom:parent '<relativePath>parent/pom.xml</relativePath>'
%pom_xpath_inject pom:project/pom:modules '<module>parent</module>'

# Maven's stage2 transport already provides httpclient and the reactor POM.
%pom_disable_module httpclient
%pom_disable_module httpclient-cache
%pom_disable_module httpclient-win
%pom_disable_module httpclient-osgi
%mvn_package :httpcomponents-client __noinstall
%mvn_package :httpcomponents-parent extras
%mvn_package :httpmime extras
%mvn_package :fluent-hc extras

# Skip publishing, site generation and release audits.
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :apache-rat-plugin .
%pom_remove_plugin :apache-rat-plugin parent
%pom_remove_plugin :maven-site-plugin parent

# Use the upstream test server fixtures directly with the packaged client.
%pom_xpath_remove "pom:dependency[pom:artifactId='httpclient' and pom:classifier='tests']" fluent-hc
cp -a httpclient/src/test/java/org/apache/http/localserver fluent-hc/src/test/java/org/apache/http/
mkdir -p fluent-hc/src/test/resources
cp -p httpclient/src/test/resources/test.keystore fluent-hc/src/test/resources/

%files extras -f .mfiles-extras
%doc README.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
