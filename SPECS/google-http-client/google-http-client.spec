# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           google-http-client
Version:        2.2.1
Release:        %autorelease
Summary:        Google HTTP client library for Java
License:        Apache-2.0
URL:            https://googleapis.github.io/google-http-java-client/
VCS:            git:https://github.com/googleapis/google-http-java-client.git
#!RemoteAsset:  sha256:da951cce9ac9eed2373bdc4fff010e11bb8f496a4ecca3c1ad0359b6da926b2f
Source0:        https://codeload.github.com/googleapis/google-http-java-client/tar.gz/refs/tags/v%{version}#/google-http-java-client-%{version}.tar.gz
#!RemoteAsset:  sha256:a08fbd84730027fc754ae28d027386fae8728064dd4a1b6428f9e821fe1129fb
Source1:        https://maven.aliyun.com/repository/central/com/google/cloud/native-image-shared-config/1.17.0/native-image-shared-config-1.17.0.pom
BuildArch:      noarch
BuildSystem:    maven
# Use the offline profiles without baseline downloads or style checks.
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -P=-clirr-compatibility-check,-animal-sniffer,-checkstyle-tests
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.j2objc:j2objc-annotations)
BuildRequires:  mvn(com.google.protobuf:protobuf-java)
BuildRequires:  mvn(io.grpc:grpc-bom:pom:)
BuildRequires:  mvn(io.grpc:grpc-context)
BuildRequires:  mvn(io.opencensus:opencensus-api)
BuildRequires:  mvn(io.opencensus:opencensus-contrib-http-util)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(xmlpull:xmlpull)
BuildRequires:  mvn(xpp3:xpp3_min)

%description
HTTP client library for Java with a pluggable transport and support for
parsing and serializing HTTP content.

%package adapters
Summary:        Additional transports and data formats for Google HTTP Client

%description adapters
Apache HttpClient transport and adapters for Gson, Jackson, protocol
buffers and XML.

%prep
%autosetup -n google-http-java-client-%{version}
mkdir shared-config
cp -p %{SOURCE1} shared-config/pom.xml
%pom_xpath_inject pom:project/pom:parent '<relativePath>shared-config/pom.xml</relativePath>'
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='google-http-client' or .='google-http-client-bom' or .='google-http-client-apache-v2' or .='google-http-client-gson' or .='google-http-client-jackson2' or .='google-http-client-xml' or .='google-http-client-protobuf')]"
%pom_xpath_inject pom:project/pom:modules '<module>shared-config</module>'

# Site reports and formatting checks are not part of packaging.
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin :maven-project-info-reports-plugin
%pom_remove_plugin :findbugs-maven-plugin
%pom_remove_plugin :fmt-maven-plugin
%pom_remove_plugin -r :nexus-staging-maven-plugin

# The packaged bundle plugin omits Doxia site rendering. Its Plexus I18N
# override for Google's Airlock repository only applies to the old renderer.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-bundle-plugin']/pom:dependencies/pom:dependency[pom:artifactId='plexus-i18n']"

# Match the annotation APIs used by Guava while keeping RequireUpperBoundDeps.
error_prone_version=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.errorprone:error_prone_annotations)')
%pom_xpath_set "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='error_prone_annotations']/pom:version" "$error_prone_version"
j2objc_version=$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(com.google.j2objc:j2objc-annotations)')
%pom_xpath_set "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='j2objc-annotations']/pom:version" "$j2objc_version"

# Use the platform BOM for the direct context dependency and for OpenCensus.
%pom_xpath_remove "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='grpc-context']"
%pom_add_dep_mgmt io.grpc:grpc-bom:any:import . '<type>pom</type>'

%pom_remove_plugin -r :build-helper-maven-plugin

# XmlPullParserFactory needs both a parser and a serializer.
%pom_change_dep xpp3:xpp3 xpp3:xpp3_min:any . google-http-client-xml

# The protobuf plugin only generates test fixtures.
%pom_xpath_remove pom:extensions google-http-client-protobuf
%pom_remove_plugin :protobuf-maven-plugin google-http-client-protobuf

%mvn_package :google-http-client-apache-v2 adapters
%mvn_package :google-http-client-gson adapters
%mvn_package :google-http-client-jackson2 adapters
%mvn_package :google-http-client-protobuf adapters
%mvn_package :google-http-client-xml adapters

%files -f .mfiles
%doc README.md
%license LICENSE

%files adapters -f .mfiles-adapters
%license LICENSE

%changelog
%autochangelog
