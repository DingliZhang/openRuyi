# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit 994081fa76c448b3dc4f74efc90403a9577ea282

Name:           aliyun-openapi-java-sdk
Version:        4.5.24
Release:        %autorelease
Summary:        Alibaba Cloud OpenAPI core, RAM and KMS for Java
License:        Apache-2.0
URL:            https://github.com/aliyun/aliyun-openapi-java-sdk
VCS:            git:https://github.com/aliyun/aliyun-openapi-java-sdk.git
#!RemoteAsset:  sha256:384fa63ccac13cc12a0cd83579c8fc3d3faeb78d7da1b6b4112bf2733f42194d
Source0:        https://codeload.github.com/aliyun/aliyun-openapi-java-sdk/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(io.opentracing:opentracing-api)
BuildRequires:  mvn(io.opentracing:opentracing-util)
BuildRequires:  mvn(javax.xml.bind:jaxb-api)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(org.ini4j:ini4j)
BuildRequires:  mvn(org.projectlombok:lombok)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
The Alibaba Cloud OpenAPI SDK provides common request handling and
authentication, Resource Access Management and Key Management Service
clients for Java applications.

%prep
%autosetup -n aliyun-openapi-java-sdk-%{commit}
# Upstream releases each service separately from this source tree. Keep
# their own versions and dependency declarations in a common reactor.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.aliyun</groupId>
  <artifactId>openapi-aggregator</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>aliyun-java-sdk-core</module>
    <module>aliyun-java-sdk-ram</module>
    <module>aliyun-java-sdk-kms</module>
  </modules>
</project>
EOF
%mvn_package :openapi-aggregator __noinstall
# Match the core module in this reactor instead of requesting a version range.
%pom_xpath_set "pom:dependency[pom:artifactId='aliyun-java-sdk-core']/pom:version" %{version} aliyun-java-sdk-{ram,kms}
for module in aliyun-java-sdk-{core,ram,kms}; do
    %pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8 "$module"
    %pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8 "$module"
done
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-gpg-plugin
%pom_remove_plugin :jacoco-maven-plugin aliyun-java-sdk-core
# The test coverage agent is unrelated to the runtime API.
%pom_xpath_inject "pom:dependency[pom:artifactId='org.jacoco.agent']" '<scope>test</scope>' aliyun-java-sdk-core
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration" '<proc>full</proc>' aliyun-java-sdk-core
%pom_remove_plugin -r :nexus-staging-maven-plugin

%files -f .mfiles
%doc README.md
%license License

%changelog
%autochangelog
