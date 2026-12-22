# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-surefire-provider
Version:        3.5.6
Release:        %autorelease
Summary:        JUnit Platform and TestNG providers for Maven Surefire
License:        Apache-2.0
URL:            https://maven.apache.org/surefire/
VCS:            git:https://github.com/apache/maven-surefire.git
#!RemoteAsset:  sha256:d88607b2d4aa2c757ff4802f5b545e6730f665c13c9ae46183b84a0833427d9f
Source0:        https://archive.apache.org/dist/maven/surefire/surefire-%{version}-source-release.zip
# Support both legacy and current TestNG configuration APIs.
Patch2006:      2006-use-compatible-testng-configurators.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :surefire-junit-platform,:surefire-testng-utils,:surefire-testng

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:common-java5)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-api)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-grouper) >= %{version}
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.junit.platform:junit-platform-engine)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit:junit-bom:pom:6.1.3)
BuildRequires:  mvn(org.testng:testng)
BuildRequires:  unzip

%description
Additional Maven Surefire test providers built against the distribution
Surefire API.

%package junit5
Summary:        JUnit Platform provider for Maven Surefire

%description junit5
The Maven Surefire JUnit Platform provider discovers and runs tests on the platform.

%package testng
Summary:        TestNG provider for Maven Surefire
Requires:       mvn(org.apache.maven.plugins:maven-surefire-plugin)

%description testng
The TestNG provider includes the TestNG integration utilities.

%prep
%autosetup -n surefire-%{version} -p1
# Use the same platform BOM as the installed JUnit engines.
%pom_xpath_set pom:properties/pom:versions.junit5 6.1.3
# Match the system libraries used by the core Surefire plugin.
find surefire-providers -path '*/src/main/java/*.java' -exec sed -i \
    -e 's/org\.apache\.maven\.surefire\.shared\.utils/org.apache.maven.shared.utils/g' \
    -e 's/org\.apache\.maven\.surefire\.shared\.lang3/org.apache.commons.lang3/g' {} +
%pom_remove_dep -r :surefire-shared-utils
%pom_add_dep org.apache.maven.shared:maven-shared-utils
%pom_add_dep org.apache.commons:commons-lang3
%pom_remove_dep -r :surefire-shadefire
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin :maven-checkstyle-plugin

# Surefire checks TestNG's version numerically when selecting a provider.
testng_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.testng:testng)')"
for module in surefire-providers/surefire-testng{,-utils}; do
    %pom_change_dep org.testng:testng "org.testng:testng:$testng_version:provided" "$module"
    %pom_xpath_remove "pom:dependency[pom:artifactId='testng']/pom:classifier" "$module"
done

%mvn_package :surefire-junit-platform junit5
%mvn_file :surefire-junit-platform maven-surefire-provider-junit5/surefire-junit-platform
for module in surefire-testng-utils surefire-testng; do
    %mvn_package ":$module" testng
    %mvn_file ":$module" "maven-surefire-provider-testng/$module"
done

%files junit5 -f .mfiles-junit5
%doc README.md
%license LICENSE NOTICE

%files testng -f .mfiles-testng
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
