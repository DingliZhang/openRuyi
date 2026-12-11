# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global rabbitmq_version 3.6.6

Name:           metrics-extra
Version:        4.2.37
Release:        %autorelease
Summary:        Dropwizard Metrics JVM, JSON, health, JMX and Graphite modules
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:3e1b22210c549df9b1aa50d002f2814df2ae83b2ef229fa07aa5ea00cbaa9b8b
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
Source1:        metrics-jvm.mf
Source2:        metrics-json.mf
Source3:        metrics-healthchecks.mf
Source4:        metrics-jmx.mf
Source5:        metrics-graphite.mf
Source6:        MetricsReportersSmoke.java

BuildArch:      noarch
BuildSystem:    maven
# The upstream unit suites require AssertJ and Mockito.
BuildOption(build):  -fj -- -Dmaven.compiler.release=8 -Dmaven.compiler.parameters=true

BuildRequires:  java-25-openjdk-devel
BuildRequires:  javapackages-tools
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations) = 2.21
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core) = 2.21.2
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind) = 2.21.2
BuildRequires:  mvn(com.rabbitmq:amqp-client) = %{rabbitmq_version}
BuildRequires:  mvn(io.dropwizard.metrics:metrics-bom:pom:) = %{version}
BuildRequires:  mvn(io.dropwizard.metrics:metrics-core) = %{version}
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

Requires:       mvn(com.rabbitmq:amqp-client) = %{rabbitmq_version}
Requires:       mvn(io.dropwizard.metrics:metrics-core) = %{version}

%description
These Dropwizard Metrics modules provide JVM gauges, JSON serialization,
application health checks, and JMX and Graphite reporting.

%prep
%autosetup -n metrics-%{version}
install -pm 0644 %{SOURCE1} metrics-jvm/manifest.mf
install -pm 0644 %{SOURCE2} metrics-json/manifest.mf
install -pm 0644 %{SOURCE3} metrics-healthchecks/manifest.mf
install -pm 0644 %{SOURCE4} metrics-jmx/manifest.mf
install -pm 0644 %{SOURCE5} metrics-graphite/manifest.mf

# Core and the BOM are supplied by the separate core package.
%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-jmx' or .='metrics-graphite')]"
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
%pom_xpath_set pom:properties/pom:jackson.version 2.21.2 metrics-json
%pom_xpath_set pom:properties/pom:jackson-databind.version 2.21.2 metrics-json
# The RabbitMQ sender uses the same API calls as the Metrics 3.2.6 sender.
%pom_xpath_set pom:properties/pom:rabbitmq.version %{rabbitmq_version} metrics-graphite
for module in metrics-jvm metrics-json metrics-healthchecks metrics-jmx metrics-graphite; do
    %pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']" "$module"
    %pom_xpath_set pom:project/pom:packaging jar "$module"
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin "$module" \
        '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
done
%mvn_package :metrics-parent __noinstall

%check
testing_cp=$(build-classpath metrics-core/metrics-core slf4j/slf4j-api \
    jackson-core/jackson-core jackson-databind/jackson-databind jackson-annotations/jackson-annotations \
    rabbitmq-java-client-3.6/amqp-client)
for module in metrics-jvm metrics-json metrics-healthchecks metrics-jmx metrics-graphite; do
    jarfile="$module/target/$module-%{version}.jar"
    jar --describe-module --file "$jarfile" | grep -F '@%{version} automatic'
    testing_cp="$testing_cp:$jarfile"
done
javac --release 8 -cp "$testing_cp" -d target/check %{SOURCE6}
java -cp "target/check:$testing_cp" MetricsReportersSmoke

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
