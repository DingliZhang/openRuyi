# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond_with jython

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
Patch1000:      1000-allow-estimated-running-thread-count.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dmaven.compiler.parameters=true

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.rabbitmq:amqp-client)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
%if %{with jython}
BuildRequires:  mvn(org.python:jython-standalone)
%endif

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
%autosetup -n metrics-%{version} -p1
install -pm 0644 %{SOURCE1} metrics-core/manifest.mf
install -pm 0644 %{SOURCE2} metrics-annotation/manifest.mf
install -pm 0644 %{SOURCE3} metrics-jvm/manifest.mf
install -pm 0644 %{SOURCE4} metrics-json/manifest.mf
install -pm 0644 %{SOURCE5} metrics-healthchecks/manifest.mf
install -pm 0644 %{SOURCE6} metrics-jmx/manifest.mf
install -pm 0644 %{SOURCE7} metrics-graphite/manifest.mf

# Keep the seven libraries and their BOM in the same reactor.
%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-jmx' or .='metrics-graphite' or .='metrics-bom')]"
# Use the packaged OSGi manifests and the system compiler configuration.
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
for module in core annotation jvm json healthchecks jmx graphite; do
    %pom_xpath_set pom:project/pom:packaging jar "metrics-$module"
    %pom_add_plugin :maven-jar-plugin "metrics-$module" \
        '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
done

# Graphite's TCP and UDP tests resolve example.com in the test JVM.
cat /etc/hosts > metrics-graphite/test.hosts
echo '127.0.0.1 example.com' >> metrics-graphite/test.hosts
%pom_add_plugin :maven-surefire-plugin metrics-graphite '
  <configuration><systemPropertyVariables>
    <jdk.net.hosts.file>${project.basedir}/test.hosts</jdk.net.hosts.file>
  </systemPropertyVariables></configuration>'

%if %{without jython}
# Only the pickle round trip needs a Jython script engine.
%pom_remove_dep org.python:jython-standalone metrics-graphite
%pom_add_plugin :maven-compiler-plugin metrics-graphite '
  <configuration><testExcludes><testExclude>**/PickledGraphiteTest.java</testExclude></testExcludes></configuration>'
%endif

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
