# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           httpcomponents-core
Version:        5.4.4
Release:        %autorelease
Summary:        Apache HttpComponents Core 5 HTTP/1.1, HTTP/2 and reactive libraries
License:        Apache-2.0
URL:            https://hc.apache.org/httpcomponents-core-5.4.x/
VCS:            git:https://github.com/apache/httpcomponents-core.git
#!RemoteAsset:  sha256:f512b5c55d5ab26d241765c8ff4e908187149515707051adca505c21b91313d4
Source0:        https://archive.apache.org/dist/httpcomponents/httpcore/source/httpcomponents-core-%{version}-src.tar.gz
#!RemoteAsset:  sha256:5dceb6ab206a419179273f15d0d2b472f9472bbb747c6c8b7e96daaf78cc4527
Source1:        https://maven.aliyun.com/repository/central/org/apache/httpcomponents/httpcomponents-parent/14/httpcomponents-parent-14.pom
BuildArch:      noarch
BuildSystem:    maven
# The TCP keepalive options in jdk.net are available with --release 11.
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -P=-animal-sniffer
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:27)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.conscrypt:conscrypt-openjdk)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)

%description
HttpCore supplies blocking and non-blocking HTTP transports for Java
applications. This package contains the HTTP/1.1, HTTP/2 and reactive libraries
in the org.apache.hc.core5 namespace.

%prep
%autosetup -c
# Core 5 and Client 5 share this parent. Keep the default parent for 4.x.
mkdir parent
cp -p %{SOURCE1} parent/pom.xml
%pom_xpath_inject pom:project/pom:parent '<relativePath/>' parent
%pom_xpath_inject pom:project/pom:parent '<relativePath>parent/pom.xml</relativePath>'
%pom_xpath_inject pom:project/pom:modules '<module>parent</module>'
%mvn_compat_version org.apache.httpcomponents:httpcomponents-parent 14
%pom_remove_plugin :apache-rat-plugin parent

%pom_disable_module httpcore5-testing
%pom_remove_dep :junit-bom
%pom_xpath_remove "pom:dependency[pom:scope='test']" httpcore5 httpcore5-h2 httpcore5-reactive
%pom_change_dep :conscrypt-openjdk-uber org.conscrypt:conscrypt-openjdk:any httpcore5-h2
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']" httpcore5

%files -f .mfiles
%doc README.md RELEASE_NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
