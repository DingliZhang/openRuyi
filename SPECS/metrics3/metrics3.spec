# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           metrics3
Version:        3.2.6
Release:        %autorelease
Summary:        Dropwizard Metrics 3 compatibility libraries
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:5000fe6018b6bfd2d3d44e7267395952dcc6e06bd0614f6a86b828fc38f1c52e
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
Source1:        metrics-core.mf
Source2:        metrics-annotation.mf
Source3:        metrics-jvm.mf
Source4:        metrics-json.mf
Source5:        metrics-healthchecks.mf
Source6:        metrics-graphite.mf
Source7:        Metrics3Smoke.java
# Use the exported Unix MXBean interface on modular JDKs while retaining custom beans.
# Downstream adaptation of https://github.com/dropwizard/metrics/blob/v4.2.37/metrics-jvm/src/main/java/com/codahale/metrics/jvm/FileDescriptorRatioGauge.java
Patch2000:      2000-read-file-descriptor-counts-via-exported-mxbean.patch

BuildArch:      noarch
BuildSystem:    maven
# The upstream unit suites require AssertJ and Mockito.
BuildOption(build):  -fj -- -Dmaven.compiler.release=8

BuildRequires:  java-25-openjdk-devel
BuildRequires:  javapackages-tools
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations) = 2.21
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = 2.21.2
BuildRequires:  mvn(com.rabbitmq:amqp-client) = 3.6.6
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

Requires:       mvn(com.rabbitmq:amqp-client) = 3.6.6

%description
The Metrics 3 API and its annotations, JVM gauges, JSON serialization,
health checks and Graphite reporters. The core library includes the Metrics
3 JMX reporter in the com.codahale.metrics package.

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
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%pom_remove_dep org.python:jython-standalone metrics-graphite
%pom_xpath_set pom:properties/pom:jackson.version 2.21.2
%pom_xpath_set pom:properties/pom:slf4j.version 1.7.36
for module in metrics-core metrics-annotation metrics-jvm metrics-json metrics-healthchecks metrics-graphite; do
    %pom_xpath_set pom:project/pom:packaging jar "$module"
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin "$module" \
        '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
done

# Keep the Metrics 4 system version and resolve the older API requests explicitly.
%mvn_compat_version io.dropwizard.metrics:metrics-parent %{version}
%mvn_compat_version io.dropwizard.metrics:metrics-core %{version} 3.2.4 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-annotation %{version}
%mvn_compat_version io.dropwizard.metrics:metrics-jvm %{version} 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-json %{version} 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-healthchecks %{version}
%mvn_compat_version io.dropwizard.metrics:metrics-graphite %{version}

%check
testing_cp=$(build-classpath slf4j/slf4j-api jackson-core/jackson-core \
    jackson-databind/jackson-databind jackson-annotations/jackson-annotations \
    rabbitmq-java-client-3.6/amqp-client)
for module in metrics-core metrics-annotation metrics-jvm metrics-json metrics-healthchecks metrics-graphite; do
    testing_cp="$testing_cp:$module/target/$module-%{version}.jar"
done
javac --release 8 -cp "$testing_cp" -d target/check %{SOURCE7}
java -cp "target/check:$testing_cp" Metrics3Smoke

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
