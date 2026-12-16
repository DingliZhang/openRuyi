# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           jxvc
Version:        0.9.4
Release:        %autorelease
Summary:        Java XML validation and schema association services
License:        Apache-2.0 AND Saxpath
URL:            https://github.com/rosslamont/jxvc
VCS:            git:https://github.com/rosslamont/jxvc.git
#!RemoteAsset:  sha256:48c3ae1cfc35cafcbae6f6d117ae372c2e804024242db8fdfa923150568ab88d
Source0:        https://codeload.github.com/rosslamont/jxvc/tar.gz/refs/tags/jxvc-master-%{version}#/%{name}-jxvc-master-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.relaxng:jing)

%description
JXVC provides XML schema association through xml-model processing
instructions and JAXP validation services for RELAX NG schemas written
in XML and compact syntax.

%prep
%autosetup -n %{name}-jxvc-master-%{version}
%pom_change_dep -r com.thaiopensource:jing org.relaxng:jing
%pom_remove_plugin :maven-javadoc-plugin
%mvn_package :jxvc-tests __noinstall
%mvn_package :test-helpers __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
