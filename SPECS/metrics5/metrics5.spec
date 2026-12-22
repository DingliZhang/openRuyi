# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Metrics5 uses the io.dropwizard.metrics5 group and Java package,
# distinct from the com.codahale.metrics API used by Metrics 3 and 4.
Name:           metrics5
Version:        5.0.8
Release:        %autorelease
Summary:        Dropwizard Metrics5 libraries and reporters
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:afee2b02c5d9c1067a64538f20a1641080bf5ce35b2f5e125447ebbee78b6d60
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.rabbitmq:amqp-client)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Metrics5 collects Java application measurements using counters, gauges,
histograms, meters and timers. The core API supports dimensional metrics.

%package extra
Summary:        JVM, JSON, health, JMX and Graphite modules for Metrics5

%description extra
Extensions provide JVM measurements, JSON serialization, health checks
and reporting to JMX and Graphite.

%prep
%autosetup -n metrics-%{version}
%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-jmx' or .='metrics-graphite' or .='metrics-bom')]"
%pom_xpath_remove pom:profiles
%pom_xpath_remove pom:build/pom:pluginManagement
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[not(pom:artifactId='maven-bundle-plugin')]"
%pom_xpath_set pom:properties/pom:slf4j.version 2
sed -i 's/org.slf4j\*;version="\[1.6.0,2.0.0)"/org.slf4j*;version="[2,3)"/' pom.xml

for module in jvm json healthchecks jmx graphite; do
    %mvn_package ":metrics-$module" extra
done

%files -f .mfiles
%doc README.md
%license LICENSE

%files extra -f .mfiles-extra
%license LICENSE

%changelog
%autochangelog
