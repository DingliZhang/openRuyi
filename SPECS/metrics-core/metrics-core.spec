# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           metrics-core
Version:        4.2.37
Release:        %autorelease
Summary:        Dropwizard Metrics core library and annotations
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:3e1b22210c549df9b1aa50d002f2814df2ae83b2ef229fa07aa5ea00cbaa9b8b
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
Source1:        metrics-core.mf
Source2:        metrics-annotation.mf
Source3:        MetricsCoreSmoke.java

BuildArch:      noarch
BuildSystem:    maven
# The upstream unit suite requires AssertJ and Mockito.
BuildOption(build):  -fj -- -Dmaven.compiler.release=8 -Dmaven.compiler.parameters=true

BuildRequires:  java-25-openjdk-devel
BuildRequires:  javapackages-tools
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Dropwizard Metrics provides counters, gauges, histograms, meters, and timers.
This package includes the core API, annotations, and Maven parent and BOM.

%prep
%autosetup -n metrics-%{version}
install -pm 0644 %{SOURCE1} metrics-core/manifest.mf
install -pm 0644 %{SOURCE2} metrics-annotation/manifest.mf

# Build the core and annotations from the upstream reactor and retain its BOM.
%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-bom')]"
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']" metrics-core
for module in metrics-core metrics-annotation; do
    %pom_xpath_set pom:project/pom:packaging jar "$module"
    %pom_add_plugin org.apache.maven.plugins:maven-jar-plugin "$module" \
        '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
done

%check
jarfile=metrics-core/target/metrics-core-%{version}.jar
jar --describe-module --file "$jarfile" | grep -F 'com.codahale.metrics@%{version} automatic'
jar --describe-module --file metrics-annotation/target/metrics-annotation-%{version}.jar | \
    grep -F 'com.codahale.metrics.annotation@%{version} automatic'
slf4j_classpath=$(build-classpath slf4j/slf4j-api)
test_classpath="$jarfile:$slf4j_classpath"
javac --release 8 -cp "$test_classpath" -d target/check %{SOURCE3}
java -cp "target/check:$test_classpath" MetricsCoreSmoke

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
