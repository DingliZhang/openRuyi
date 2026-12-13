# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global test_version 5.9
%global perf_version 1.0.7
%global parent_version 1.7

Name:           jetty-test-helper
Version:        %{test_version}
Release:        %autorelease
Summary:        JUnit helpers for testing Eclipse Jetty
License:        EPL-1.0 OR Apache-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.toolchain.git
#!RemoteAsset:  sha256:f8ad47f89367db7b037d4f3024e2181bf8b5f44ad842fea51de3d6dcd9962132
Source0:        https://codeload.github.com/jetty/jetty.toolchain/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
# The test helper tag carries development snapshots of the other modules.
#!RemoteAsset:  sha256:91457af20c9bd185708fa9e1651429f4b00ef75a24c5f6bc4b82bf72da62ccc3
Source1:        https://codeload.github.com/jetty/jetty.toolchain/tar.gz/refs/tags/jetty-perf-helper-%{perf_version}#/jetty.toolchain-jetty-perf-helper-%{perf_version}.tar.gz
#!RemoteAsset:  sha256:e37628663046fa367093de0cfd524d3f5cd791e5a254f8257f26ce2672358758
Source2:        https://codeload.github.com/jetty/jetty.toolchain/tar.gz/refs/tags/jetty-toolchain-%{parent_version}#/jetty.toolchain-jetty-toolchain-%{parent_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Jetty's shared JUnit extensions, fixtures, filesystem helpers and matchers.

%package -n jetty-perf-helper
Version:        %{perf_version}
Summary:        Measurement utilities for Jetty performance tests

%description -n jetty-perf-helper
These classes record timing measurements and summarize their distribution
with HdrHistogram.

%prep
%autosetup -n jetty-toolchain-%{name}-%{test_version}

# Select the released modules and their common parent from the toolchain.
rm -r jetty-toolchain jetty-perf-helper
tar -xf %{SOURCE1} --strip-components=1 jetty-toolchain-jetty-perf-helper-%{perf_version}/jetty-perf-helper
tar -xf %{SOURCE2} --strip-components=1 jetty-toolchain-jetty-toolchain-%{parent_version}/jetty-toolchain
%pom_xpath_remove 'pom:project/pom:modules/pom:module[not(.="jetty-test-helper" or .="jetty-perf-helper" or .="jetty-toolchain")]'
%pom_xpath_remove pom:project/pom:profiles
%pom_remove_plugin :maven-source-plugin jetty-test-helper
%pom_remove_plugin :maven-javadoc-plugin jetty-test-helper
%pom_remove_plugin :maven-remote-resources-plugin jetty-test-helper
%pom_remove_plugin :maven-pmd-plugin jetty-test-helper
%pom_remove_plugin :license-maven-plugin jetty-test-helper

resources=jetty-artifact-remote-resources/src/main/resources
for module in jetty-test-helper jetty-perf-helper; do
    install -Dpm 0644 "$resources/META-INF/LICENSE" "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 "$resources/META-INF/NOTICE.txt" "$module/src/main/resources/META-INF/NOTICE.txt"
    install -Dpm 0644 "$resources/about.html" "$module/src/main/resources/about.html"
done

%mvn_package :jetty-toolchain-build-crutch __noinstall
%mvn_package :jetty-perf-helper perf

%files -f .mfiles
%license jetty-test-helper/src/main/resources/META-INF/LICENSE
%license jetty-test-helper/src/main/resources/META-INF/NOTICE.txt

%files -n jetty-perf-helper -f .mfiles-perf
%license jetty-perf-helper/src/main/resources/META-INF/LICENSE
%license jetty-perf-helper/src/main/resources/META-INF/NOTICE.txt

%changelog
%autochangelog
