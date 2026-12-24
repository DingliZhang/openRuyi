# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dropwizard-hadoop-metrics2
Version:        0.1.2
Release:        %autorelease
Summary:        Dropwizard Metrics reporter for the Hadoop Metrics2 system
License:        Apache-2.0
URL:            https://github.com/joshelser/dropwizard-hadoop-metrics2
VCS:            git:https://github.com/joshelser/dropwizard-hadoop-metrics2.git
#!RemoteAsset:  sha256:351dd6123f230c5419ee8df6d401e83ab64fb97f068b62c9513aa1b99c157e4d
Source0:        https://codeload.github.com/joshelser/dropwizard-hadoop-metrics2/tar.gz/refs/tags/dropwizard-metrics-hadoop-metrics2-reporter-%{version}#/dropwizard-hadoop-metrics2-dropwizard-metrics-hadoop-metrics2-reporter-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core:3.1.0)
BuildRequires:  mvn(org.apache.hadoop:hadoop-common)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
This reporter exports Dropwizard metric registries through the Hadoop
Metrics2 API, using the same metrics interface as the Hive metastore.

%prep
%autosetup -n %{name}-dropwizard-metrics-hadoop-metrics2-reporter-%{version}
%pom_xpath_set pom:properties/pom:dropwizard-metrics.version 3.1.0
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-gpg-plugin

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
