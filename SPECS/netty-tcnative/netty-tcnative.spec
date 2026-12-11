# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netty-tcnative
Version:        2.0.75.Final
Release:        %autorelease
Summary:        Netty TLS Java bindings
License:        Apache-2.0
URL:            https://github.com/netty/netty-tcnative
VCS:            git:https://github.com/netty/netty-tcnative.git
#!RemoteAsset:  sha256:da25133a6e4be3edc2291dbf2d2d2813b855dc978f982f0661f56a305aed555f
Source0:        https://codeload.github.com/netty/netty-tcnative/tar.gz/refs/tags/netty-tcnative-parent-%{version}#/netty-tcnative-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -f -- -pl openssl-classes -am -Dos.detected.name=linux -Dos.detected.arch=%{_arch} -Dos.detected.classifier=linux-%{_arch}

BuildRequires:  maven-local
BuildRequires:  mvn(io.github.dmlloyd.module-info:module-info)
BuildRequires:  mvn(io.netty:netty-jni-util::sources:) = 0.0.10.Final
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)

%description
These Java classes expose the TLS bindings used by Netty's native providers.

%prep
%autosetup -n netty-tcnative-netty-tcnative-parent-%{version}
%pom_xpath_remove pom:parent
%pom_xpath_remove 'pom:build/pom:extensions/pom:extension[pom:artifactId="os-maven-plugin"]'
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :japicmp-maven-plugin
%pom_remove_plugin :nexus-staging-maven-plugin
# Native unit tests run when the TLS native providers are built.
%pom_remove_dep :netty-build-common
%pom_remove_dep org.junit.jupiter:junit-jupiter-api
%pom_remove_dep org.junit.jupiter:junit-jupiter-engine

%build -p
%mvn_compat_version 'io.netty:*' %{version}

%check
jar tf openssl-classes/target/netty-tcnative-classes-%{version}.jar > class-contents
grep -Fx 'io/netty/internal/tcnative/SSL.class' class-contents
grep -Fx 'io/netty/internal/tcnative/Library.class' class-contents
grep -Fx 'META-INF/versions/11/module-info.class' class-contents

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
