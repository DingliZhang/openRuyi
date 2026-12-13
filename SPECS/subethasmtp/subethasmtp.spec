# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           subethasmtp
Version:        5.2.8
Release:        %autorelease
Summary:        Embeddable SMTP server and Wiser test server for Java
License:        Apache-2.0
URL:            https://github.com/davidmoten/subethasmtp
#!RemoteAsset:  sha256:948271de2d9cad86071f5363e2fb9a8ab651585cc2fd7186160e4ad4ffe0d78d
Source0:        https://codeload.github.com/davidmoten/subethasmtp/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.github.davidmoten:junit-extras)
BuildRequires:  mvn(com.google.code.findbugs:findbugs-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.sun.mail:javax.mail)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-reload4j)

%description
SubEthaSMTP provides a server-side SMTP library and the in-process Wiser
server for testing applications that send mail.

%prep
%autosetup
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>com.github.davidmoten</groupId>'
%pom_remove_plugin :jacoco-maven-plugin
%pom_change_dep com.sun.mail:jakarta.mail com.sun.mail:javax.mail
%pom_change_dep org.slf4j:slf4j-log4j12 org.slf4j:slf4j-reload4j
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j

# Both uses of guava-mini are available in the system Guava.
%pom_change_dep :guava-mini com.google.guava:guava
find src/main -name '*.java' -exec sed -i \
    -e 's/com.github.davidmoten.guavamini.Preconditions/com.google.common.base.Preconditions/' \
    -e 's/com.github.davidmoten.guavamini.annotations.VisibleForTesting/com.google.common.annotations.VisibleForTesting/' {} +

%files -f .mfiles
%doc README.md ChangeLog.md
%license LICENSE.txt

%changelog
%autochangelog
