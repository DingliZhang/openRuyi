# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           flink-connector-parent
Version:        1.0.0
Release:        %autorelease
Summary:        Shared Maven parent for Apache Flink connectors
License:        Apache-2.0
URL:            https://github.com/apache/flink-connector-shared-utils
VCS:            git:https://github.com/apache/flink-connector-shared-utils.git
#!RemoteAsset:  sha256:6a81dedcae17c9a4d5f8c1408b8e3c36e8716ba97d43dc2b99ea79e474c0face
Source0:        https://codeload.github.com/apache/flink-connector-shared-utils/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache:apache:pom:20)

%description
Apache Flink connectors use this parent POM to configure compilation,
testing and packaging outside the main Flink source tree.

%prep
%autosetup -n flink-connector-shared-utils-%{version}
# The IDE configuration has no role in the packaged parent.
%pom_remove_plugin :maven-eclipse-plugin

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
