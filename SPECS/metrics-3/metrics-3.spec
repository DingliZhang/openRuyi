# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           metrics-3
Version:        3.2.6
Release:        %autorelease
Summary:        Dropwizard Metrics 3 compatibility libraries
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:5000fe6018b6bfd2d3d44e7267395952dcc6e06bd0614f6a86b828fc38f1c52e
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
Source1:        metrics3-core.mf
Source2:        metrics3-annotation.mf
Source3:        metrics3-jvm.mf
Source4:        metrics3-json.mf
Source5:        metrics3-healthchecks.mf
Source6:        metrics3-graphite.mf
BuildArch:      noarch
BuildSystem:    maven

# Use the exported Unix MXBean interface on modular JDKs while retaining custom beans.
# Downstream adaptation of https://github.com/dropwizard/metrics/blob/v4.2.37/metrics-jvm/src/main/java/com/codahale/metrics/jvm/FileDescriptorRatioGauge.java
Patch2000:      2000-read-file-descriptor-counts-via-exported-mxbean.patch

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
Requires:       mvn(com.rabbitmq:amqp-client)

%description
Metrics 3 provides the original JMX reporter in the core library and
the older JSON report format used by Hadoop, HBase and Hive.

%prep
%autosetup -n metrics-%{version} -p1
install -pm 0644 %{SOURCE1} metrics-core/manifest.mf
install -pm 0644 %{SOURCE2} metrics-annotation/manifest.mf
install -pm 0644 %{SOURCE3} metrics-jvm/manifest.mf
install -pm 0644 %{SOURCE4} metrics-json/manifest.mf
install -pm 0644 %{SOURCE5} metrics-healthchecks/manifest.mf
install -pm 0644 %{SOURCE6} metrics-graphite/manifest.mf

%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-graphite')]"
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles

for module in core annotation jvm json healthchecks graphite; do
    %pom_xpath_set pom:project/pom:packaging jar "metrics-$module"
    %pom_add_plugin :maven-jar-plugin "metrics-$module" \
        '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
done

# The JMX reporter moved packages in 4.x. Keep only the coordinates
# requested by the consumers of the older API.
%mvn_compat_version io.dropwizard.metrics:metrics-parent %{version}
%mvn_compat_version io.dropwizard.metrics:metrics-core %{version} 3.2.4 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-annotation %{version}
%mvn_compat_version io.dropwizard.metrics:metrics-jvm %{version} 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-json %{version} 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-healthchecks %{version}
%mvn_compat_version io.dropwizard.metrics:metrics-graphite %{version}

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
