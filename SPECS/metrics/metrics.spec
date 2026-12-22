# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global codegen_commit 5df4512d1615444abc39bdc10b8701caaca9d31d
%bcond bootstrap 1

Name:           metrics
Version:        4.2.40
Release:        %autorelease
Summary:        Dropwizard Metrics libraries and reporters
License:        Apache-2.0
URL:            https://metrics.dropwizard.io/
VCS:            git:https://github.com/dropwizard/metrics.git
#!RemoteAsset:  sha256:4efe3a5306f5a61ebae7bdefe6043393f60deb56ecabf41f6c3c295ebbf83195
Source0:        https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{version}#/metrics-%{version}.tar.gz
Source1:        metrics-core.mf
Source2:        metrics-annotation.mf
Source3:        metrics-jvm.mf
Source4:        metrics-json.mf
Source5:        metrics-healthchecks.mf
Source6:        metrics-jmx.mf
Source7:        metrics-graphite.mf
# The RabbitMQ client needs metrics-core. Only use its API sources to compile
# the Graphite adapter when building the Metrics packages for the first time.
#!RemoteAsset:  sha256:176e792d7446902f22aacc99e65be8224671227cfe5110f44cb1a7b69929c9b4
Source8:        https://codeload.github.com/rabbitmq/rabbitmq-java-client/tar.gz/refs/tags/v5.39.0#/rabbitmq-java-client-5.39.0.tar.gz
#!RemoteAsset:  sha256:9362cff9d957d9c7acf0b2933962ba9d094b2fda8fe66d0471da31f51905ef34
Source9:        https://codeload.github.com/rabbitmq/rabbitmq-codegen/tar.gz/%{codegen_commit}#/rabbitmq-codegen-%{codegen_commit}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
%if %{with bootstrap}
BuildRequires:  python3
BuildRequires:  mvn(io.netty:netty-buffer)
BuildRequires:  mvn(io.netty:netty-codec)
BuildRequires:  mvn(io.netty:netty-common)
BuildRequires:  mvn(io.netty:netty-handler)
BuildRequires:  mvn(io.netty:netty-transport)
%else
BuildRequires:  mvn(com.rabbitmq:amqp-client)
%endif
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
sed -i 's/@VERSION@/%{version}/g' metrics-*/manifest.mf
%if %{with bootstrap}
# Only the AMQP sender needs the client. The extra RPM requires it explicitly.
%pom_xpath_inject "pom:dependency[pom:artifactId='amqp-client']" '<optional>true</optional>' metrics-graphite
tar -xf %{SOURCE8}
tar -xf %{SOURCE9}
export codegen_dir=$PWD/rabbitmq-codegen-%{codegen_commit}
pushd rabbitmq-java-client-5.39.0
export PYTHONPATH=$codegen_dir
protocol=$PYTHONPATH/amqp-rabbitmq-0.9.1.json
python3 codegen.py header "$protocol" src/main/java/com/rabbitmq/client/AMQP.java
python3 codegen.py body "$protocol" src/main/java/com/rabbitmq/client/impl/AMQImpl.java
popd
%endif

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

%build
%if %{with bootstrap}
%mvn_build -j -f -- -Dmaven.compiler.release=8 -pl '!metrics-graphite'
cp=$(xmvn-resolve -c org.slf4j:slf4j-api io.netty:netty-{buffer,codec,common,handler,transport})
find metrics-graphite/src/main/java -name '*.java' | LC_ALL=C sort > graphite-sources
# Resolve RabbitMQ symbols without emitting the client classes.
javac --release 8 -implicit:none -encoding UTF-8 -d graphite-classes \
    -cp "metrics-core/target/classes:$cp" \
    -sourcepath rabbitmq-java-client-5.39.0/src/main/java @graphite-sources
jar --create --file metrics-graphite.jar --manifest metrics-graphite/manifest.mf -C graphite-classes .
%mvn_artifact metrics-graphite/pom.xml metrics-graphite.jar
%else
%mvn_build -j -f -- -Dmaven.compiler.release=8
%endif

%install
%mvn_install

%files core -f .mfiles-core
%doc README.md
%license LICENSE

%files extra -f .mfiles-extra
%doc README.md
%license LICENSE

%changelog
%autochangelog
