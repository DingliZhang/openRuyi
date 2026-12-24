# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jpmml-parent
Version:        1.1.0
Release:        %autorelease
Summary:        Shared Maven parent for Java PMML libraries
License:        BSD-3-Clause
URL:            https://github.com/jpmml/jpmml-parent
VCS:            git:https://github.com/jpmml/jpmml-parent.git
#!RemoteAsset:  sha256:89b789342c2c00054e47cb52ac98fcfa3216a2f3678f4aa52358168638956c74
Source0:        https://codeload.github.com/jpmml/jpmml-parent/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(org.junit:junit-bom:pom:6.1.3)

%description
The JPMML parent supplies the shared compiler configuration and dependency
management for the Java implementation of the Predictive Model Markup
Language.

%prep
%autosetup -n jpmml-parent-%{version}
# The downstream build does not collect coverage or publish reports.
%pom_remove_plugin :jacoco-maven-plugin
%pom_remove_plugin :maven-enforcer-plugin

%build
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
