# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           jsr311-api
Version:        1.1.1
Release:        %autorelease
Summary:        JAX-RS 1 API for RESTful web services
License:        CDDL-1.0
URL:            https://github.com/javaee/jsr311
VCS:            git:https://github.com/javaee/jsr311.git
#!RemoteAsset:  sha256:6b6f61743fe0772262cb4bced42ba5f13e9eb83468895f6b165edb6c79f6462c
Source0:        https://codeload.github.com/javaee/jsr311/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
# Upstream refers to the CDDL in the source headers without shipping its text.
#!RemoteAsset:  sha256:fde9ef48461569987d09cac803379245dfda04e7751075f39b578a0ce927d470
Source1:        https://raw.githubusercontent.com/spdx/license-list-data/v3.27.0/text/CDDL-1.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
JSR 311 defines the original Java REST annotations, resource interfaces
and provider contracts. Applications using Jersey 1 need this API on a
separate class path from providers that implement JAX-RS 2.

%prep
%autosetup -n jsr311-%{name}-%{version}
cp -p %{SOURCE1} CDDL-1.0.txt

%pom_xpath_remove pom:build/pom:extensions
%pom_xpath_remove pom:project/pom:repositories
%pom_remove_plugin :buildnumber-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_remove pom:manifestEntries/pom:Build-Id
%pom_xpath_set pom:configuration/pom:source 8
%pom_xpath_set pom:configuration/pom:target 8

%files -f .mfiles
%doc README.txt
%license CDDL-1.0.txt

%changelog
%autochangelog
