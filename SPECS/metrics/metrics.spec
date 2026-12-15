# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond_with jython
%global compat_version 3.2.6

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
#!RemoteAsset:  sha256:5000fe6018b6bfd2d3d44e7267395952dcc6e06bd0614f6a86b828fc38f1c52e
Source10:       https://codeload.github.com/dropwizard/metrics/tar.gz/refs/tags/v%{compat_version}#/metrics-%{compat_version}.tar.gz
Source11:       metrics3-core.mf
Source12:       metrics3-annotation.mf
Source13:       metrics3-jvm.mf
Source14:       metrics3-json.mf
Source15:       metrics3-healthchecks.mf
Source16:       metrics3-graphite.mf
# Account for the ForkJoinPool running thread estimate on JDK 25.
# https://github.com/dropwizard/metrics/pull/4964
Patch1000:      1000-allow-estimated-running-thread-count.patch
# Use the exported Unix MXBean interface on modular JDKs while retaining custom beans.
# Downstream adaptation of https://github.com/dropwizard/metrics/blob/v4.2.37/metrics-jvm/src/main/java/com/codahale/metrics/jvm/FileDescriptorRatioGauge.java
Patch2000:      2000-read-file-descriptor-counts-via-exported-mxbean.patch
# Update Metrics 3 console and snapshot tests for modern JDKs and Mockito.
Patch2001:      2001-update-legacy-tests-for-modern-jdks.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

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
# XMvn may see the compatibility artifact first when generating sibling dependencies.
Requires:       mvn(io.dropwizard.metrics:metrics-core) = %{version}
Requires:       mvn(com.rabbitmq:amqp-client)

%description extra
These modules provide JVM gauges, JSON serialization, application health
checks, and JMX and Graphite reporting.

%global metrics_version %{version}

%package -n metrics3
Version:        %{compat_version}
Summary:        Dropwizard Metrics 3 compatibility libraries
Requires:       mvn(com.rabbitmq:amqp-client)

%description -n metrics3
Metrics 3 provides the original JMX reporter in the core library and
the older JSON report format used by Hadoop, HBase and Hive.

%prep
%autosetup -n metrics-%{metrics_version} -a 10 -N
%patch -P 1000 -p1
mv metrics-%{compat_version} compat
%patch -P 2000 -p1 -d compat
%patch -P 2001 -p1 -d compat
install -pm 0644 %{SOURCE1} metrics-core/manifest.mf
install -pm 0644 %{SOURCE2} metrics-annotation/manifest.mf
install -pm 0644 %{SOURCE3} metrics-jvm/manifest.mf
install -pm 0644 %{SOURCE4} metrics-json/manifest.mf
install -pm 0644 %{SOURCE5} metrics-healthchecks/manifest.mf
install -pm 0644 %{SOURCE6} metrics-jmx/manifest.mf
install -pm 0644 %{SOURCE7} metrics-graphite/manifest.mf

# Build the default libraries, BOM and compatibility modules together.
%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-jmx' or .='metrics-graphite' or .='metrics-bom')]"
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
%pom_xpath_inject pom:properties '<maven.compiler.parameters>true</maven.compiler.parameters>'
%pom_xpath_inject '/pom:project/pom:modules' '<module>compat</module>'
pushd compat
install -pm 0644 %{SOURCE11} metrics-core/manifest.mf
install -pm 0644 %{SOURCE12} metrics-annotation/manifest.mf
install -pm 0644 %{SOURCE13} metrics-jvm/manifest.mf
install -pm 0644 %{SOURCE14} metrics-json/manifest.mf
install -pm 0644 %{SOURCE15} metrics-healthchecks/manifest.mf
install -pm 0644 %{SOURCE16} metrics-graphite/manifest.mf

%pom_xpath_remove "pom:modules/pom:module[not(.='metrics-core' or .='metrics-annotation' or .='metrics-jvm' or .='metrics-json' or .='metrics-healthchecks' or .='metrics-graphite')]"
%pom_xpath_remove pom:build
%pom_xpath_remove pom:profiles
%pom_change_dep org.mockito:mockito-all org.mockito:mockito-core
# Mockito 5 renamed the matcher API and the no-interactions assertion.
find metrics-{core,jvm,healthchecks,json,graphite}/src/test -name '*.java' -exec \
    sed -i -e 's/org.mockito.Matchers/org.mockito.ArgumentMatchers/g' \
           -e 's/verifyZeroInteractions/verifyNoInteractions/g' {} +
popd

# Both releases use the packaged manifests and the same Graphite test setup.
for tree in . compat; do
    pushd "$tree"
    modules="core annotation jvm json healthchecks graphite"
    if [ "$tree" = . ]; then
        modules="$modules jmx"
    fi
    for module in $modules; do
        %pom_xpath_set pom:project/pom:packaging jar "metrics-$module"
        %pom_add_plugin :maven-jar-plugin "metrics-$module" \
            '<configuration><archive><manifestFile>manifest.mf</manifestFile></archive></configuration>'
    done
    # Resolve example.com on loopback for Graphite's TCP and UDP tests.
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
    popd
done

# The JMX reporter moved packages in 4.x. Keep only the coordinates
# requested by the consumers of the older API.
%mvn_compat_version io.dropwizard.metrics:metrics-parent:*::%{compat_version} %{compat_version}
%mvn_compat_version io.dropwizard.metrics:metrics-core:*::%{compat_version} %{compat_version} 3.2.4 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-annotation:*::%{compat_version} %{compat_version}
%mvn_compat_version io.dropwizard.metrics:metrics-jvm:*::%{compat_version} %{compat_version} 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-json:*::%{compat_version} %{compat_version} 3.1.0
%mvn_compat_version io.dropwizard.metrics:metrics-healthchecks:*::%{compat_version} %{compat_version}
%mvn_compat_version io.dropwizard.metrics:metrics-graphite:*::%{compat_version} %{compat_version}

for module in parent core annotation jvm json healthchecks graphite; do
    %mvn_package "io.dropwizard.metrics:metrics-$module:*::%{compat_version}" compat
    %mvn_file "io.dropwizard.metrics:metrics-$module:*::%{compat_version}" "metrics3/metrics-$module"
done

%mvn_package :metrics-parent:*::%{metrics_version} core
%mvn_file :metrics-parent:*::%{metrics_version} metrics-core/metrics-parent
%mvn_package :metrics-bom core
%mvn_file :metrics-bom metrics-core/metrics-bom
for module in core annotation; do
    %mvn_package ":metrics-$module:*::%{metrics_version}" core
    %mvn_file ":metrics-$module:*::%{metrics_version}" "metrics-core/metrics-$module"
done
for module in jvm json healthchecks jmx graphite; do
    %mvn_package ":metrics-$module:*::%{metrics_version}" extra
    %mvn_file ":metrics-$module:*::%{metrics_version}" "metrics-extra/metrics-$module"
done

%files core -f .mfiles-core
%doc README.md
%license LICENSE

%files extra -f .mfiles-extra
%doc README.md
%license LICENSE

%files -n metrics3 -f .mfiles-compat
%doc compat/README.md
%license compat/LICENSE

%changelog
%autochangelog
