# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           metrics
Version:        4.2.37
Release:        %autorelease
Summary:        Dropwizard Metrics libraries and reporters
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:3e1b22210c549df9b1aa50d002f2814df2ae83b2ef229fa07aa5ea00cbaa9b8b
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
Source1:        metrics-core.mf
Source2:        metrics-annotation.mf
Source3:        metrics-jvm.mf
Source4:        metrics-json.mf
Source5:        metrics-healthchecks.mf
Source6:        metrics-jmx.mf
Source7:        metrics-graphite.mf
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.rabbitmq:amqp-client)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Metrics collects and reports measurements for Java applications.

%package core
Summary:        Dropwizard Metrics core library and annotations

%description core
Dropwizard Metrics provides counters, gauges, histograms, meters, and timers.
This package includes the core API, annotations, and Maven parent and BOM.

%package extra
Summary:        Dropwizard Metrics JVM, JSON, health, JMX and Graphite modules
Requires:       mvn(com.rabbitmq:amqp-client)

%description extra
These modules provide JVM gauges, JSON serialization, application health
checks, and JMX and Graphite reporting.

%prep
%autosetup -n metrics-%{version}
install -pm 0644 %{SOURCE1} metrics-core/manifest.mf
install -pm 0644 %{SOURCE2} metrics-annotation/manifest.mf
install -pm 0644 %{SOURCE3} metrics-jvm/manifest.mf
install -pm 0644 %{SOURCE4} metrics-json/manifest.mf
install -pm 0644 %{SOURCE5} metrics-healthchecks/manifest.mf
install -pm 0644 %{SOURCE6} metrics-jmx/manifest.mf
install -pm 0644 %{SOURCE7} metrics-graphite/manifest.mf

%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-jmx' or .='metrics-graphite' or .='metrics-bom')]"
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
%pom_xpath_inject pom:properties '<maven.compiler.parameters>true</maven.compiler.parameters>'

for module in core annotation jvm json healthchecks graphite jmx; do
    %pom_xpath_set pom:project/pom:packaging jar "metrics-$module"
    %pom_add_plugin :maven-jar-plugin "metrics-$module" \
        '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
done

%mvn_package :metrics-parent core
%mvn_file :metrics-parent metrics-core/metrics-parent
%mvn_package :metrics-bom core
%mvn_file :metrics-bom metrics-core/metrics-bom
for module in core annotation; do
    %mvn_package ":metrics-$module" core
    %mvn_file ":metrics-$module" "metrics-core/metrics-$module"
done
for module in jvm json healthchecks jmx graphite; do
    %mvn_package ":metrics-$module" extra
    %mvn_file ":metrics-$module" "metrics-extra/metrics-$module"
done

%files core -f .mfiles-core
%doc README.md
%license LICENSE

%files extra -f .mfiles-extra
%doc README.md
%license LICENSE

%changelog
%autochangelog
