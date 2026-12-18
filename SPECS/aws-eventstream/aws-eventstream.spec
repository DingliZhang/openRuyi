# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aws-eventstream
Version:        1.0.1
Release:        %autorelease
Summary:        AWS event stream encoder and decoder for Java
License:        Apache-2.0
URL:            https://github.com/awslabs/aws-eventstream-java
VCS:            git:https://github.com/awslabs/aws-eventstream-java.git
#!RemoteAsset:  sha256:3bcdbddc8c546ffb24dcdc7a670de7feb1e7b807a1bcca7ff740e7c4bfd3c19a
Source0:        https://codeload.github.com/awslabs/aws-eventstream-java/tar.gz/7be2dd80e12f8835674c8ffb0f4a2efb64c7b585#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local

%description
This library implements the AWS event stream wire protocol in Java. It
provides message framing, checksum validation and header conversion for
streaming SDK clients.

%prep
%autosetup -n aws-eventstream-java-7be2dd80e12f8835674c8ffb0f4a2efb64c7b585
# Jupiter support is included in the current Surefire plugin.
%pom_remove_plugin :maven-surefire-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
