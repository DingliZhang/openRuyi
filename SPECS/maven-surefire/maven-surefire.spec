# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This plugin is required by the normal Maven test lifecycle.
%bcond bootstrap 1

Name:           maven-surefire
Version:        3.5.6
Release:        %autorelease
Summary:        Test execution framework for Maven
License:        Apache-2.0
URL:            https://maven.apache.org/surefire/
VCS:            git:https://github.com/apache/maven-surefire.git
#!RemoteAsset:  sha256:d88607b2d4aa2c757ff4802f5b545e6730f665c13c9ae46183b84a0833427d9f
Source0:        https://archive.apache.org/dist/maven/surefire/surefire-%{version}-source-release.zip
# Preserve Surefire fork environment exclusions with Maven Shared Utils.
Patch2003:      2003-preserve-fork-environment-exclusions.patch
# Use system libraries for both Surefire launch paths.
Patch2004:      2004-use-unshaded-libraries-in-the-test-classpath.patch
BuildArch:      noarch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-common-artifact-filters)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
%endif

# The forked test runner uses ps to track the parent Maven process.
Requires:       procps-ng


%description
Surefire provides the APIs and process launcher used by the Maven test
lifecycle to select, execute, and report tests.

%package plugin
Summary:        Maven plugin for running unit tests
Requires:       (%{name}-provider-junit = %{version}-%{release} if junit-4)

%description plugin
The Maven Surefire Plugin runs tests during the test phase of a Maven build.

%package provider-junit
Summary:        JUnit provider for Maven Surefire

%description provider-junit
The JUnit provider runs JUnit 3 and JUnit 4 tests through Surefire.

%package -n maven-failsafe-plugin
Summary:        Maven plugin for running integration tests

%description -n maven-failsafe-plugin
The Maven Failsafe Plugin runs integration tests and reports their results
after the post-integration-test phase.

%prep
%autosetup -n surefire-%{version} -p1
%if %{without bootstrap}
# Only JUnit 4 providers are built here. Inherit the JUnit Platform BOM
# already supplied by maven-parent for the rest of the reactor.
%pom_xpath_remove pom:properties/pom:versions.junit5
%endif
# Use the system libraries that surefire-shared-utils would shade.
find . -path '*/src/main/java/*.java' -exec sed -i \
    -e 's/org\.apache\.maven\.surefire\.shared\.utils/org.apache.maven.shared.utils/g' \
    -e 's/org\.apache\.maven\.surefire\.shared\.lang3/org.apache.commons.lang3/g' \
    -e 's/org\.apache\.maven\.surefire\.shared\.compress/org.apache.commons.compress/g' {} +
%pom_remove_dep -r :surefire-shared-utils
%pom_add_dep commons-io:commons-io
%pom_add_dep org.apache.commons:commons-lang3
# Only JarManifestForkConfiguration uses Commons Compress. Putting it in
# surefire-booter shadows the classes under test when building the library.
%pom_add_dep org.apache.commons:commons-compress maven-surefire-common
%pom_add_dep org.apache.maven.shared:maven-shared-utils
# Use the JavaCC plugin supplied by the bootstrap and system repositories.
%pom_xpath_set "pom:plugin[pom:artifactId='javacc-maven-plugin']/pom:groupId" org.codehaus.mojo surefire-grouper
# Test providers for JUnit Platform and TestNG are built after this
# plugin and their frameworks. Keep JUnit 4 grouping in the base build.
# The shipped test plugin references the previous release of the
# bootstrap provider even when Maven skips test execution.
%pom_remove_dep -r :surefire-shadefire
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin :maven-checkstyle-plugin
# The site archive is only unpacked in the pre-site documentation phase.
%pom_remove_dep ::::site-source maven-failsafe-plugin
%pom_remove_plugin :maven-assembly-plugin maven-surefire-plugin
%pom_xpath_remove "pom:execution[starts-with(pom:id, 'junit-4.')]" surefire-providers/common-junit48

%mvn_package ':*surefire-plugin*' surefire-plugin
%mvn_package ':*{junit,failsafe-plugin}*' @1
%mvn_package ':*tests*' __noinstall

%build
export JAVA_HOME=%{java_home}
%mvn_build -j -f -- -am -pl \
    :maven-surefire-plugin,:maven-failsafe-plugin,:surefire-junit3,:surefire-junit4,:surefire-junit47

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files plugin -f .mfiles-surefire-plugin

%files provider-junit -f .mfiles-junit

%files -n maven-failsafe-plugin -f .mfiles-failsafe-plugin

%changelog
%autochangelog
