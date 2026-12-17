# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Mockito and AssertJ both require the JUnit Platform provider to build.
%bcond mocking_tests 0

Name:           maven-surefire-provider
Version:        3.2.2
Release:        %autorelease
Summary:        JUnit Platform and TestNG providers for Maven Surefire
License:        Apache-2.0
URL:            https://maven.apache.org/surefire/
VCS:            git:https://github.com/apache/maven-surefire.git
#!RemoteAsset:  sha256:12fa2c1f9bcb3563547bb077a5e07c75ef3cd4942b23761ead395026c9f80ac3
Source0:        https://archive.apache.org/dist/maven/surefire/surefire-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

# Stage 2 already supplies the core Surefire artifacts from this release.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :surefire-junit-platform,:surefire-grouper,:surefire-testng-utils,:surefire-testng
BuildOption(build):  -Djacoco.agent=

BuildRequires:  javacc
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:common-java5)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-api)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  mvn(org.testng:testng)
BuildRequires:  unzip
%if %{with mocking_tests}
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

%patchlist
# Keep the JUnit 4 tests with standard reflection under the distribution JDK.
# https://github.com/powermock/powermock/issues/783
2000-use-testng-method-fixture-with-current-api.patch
# Keep version-specific legacy method calls with a modern compilation classpath.
# Downstream for https://github.com/apache/maven-surefire/tree/surefire-3.2.2/surefire-providers/surefire-testng
2001-call-legacy-testng-setters-reflectively.patch
# Handle the TestNG reporter configuration class relocation.
# Downstream for https://github.com/apache/maven-surefire/blob/surefire-3.2.2/surefire-providers/surefire-testng/src/main/java/org/apache/maven/surefire/testng/conf/TestNGMapConfigurator.java
2002-resolve-the-relocated-testng-reporter-config.patch

# Use standard reflection for the provider's unit tests.
2003-keep-platform-provider-tests-without-powermock.patch
# Use JDK reflection for the TestNG reporter tests.
2004-use-reflection-in-testng-reporter-test.patch
# Adapt Surefire test descriptors to JUnit Platform 1.14.
2005-adapt-provider-tests-to-junit-platform.patch

%description
Additional Maven Surefire test providers built against the distribution
Surefire API.

%package junit5
Summary:        JUnit Platform provider for Maven Surefire

%description junit5
The Maven Surefire JUnit Platform provider discovers and runs JUnit 5 tests.

%package testng
Summary:        TestNG provider and group expression parser for Maven Surefire
Requires:       mvn(org.apache.maven.plugins:maven-surefire-plugin)

%description testng
The TestNG provider includes the group expression parser and TestNG utilities.

%prep
%autosetup -n surefire-%{version} -p1
# Built against the unshaded libraries used by the installed Surefire release.
platform=surefire-providers/surefire-junit-platform
sed -i -e 's/org\.apache\.maven\.surefire\.shared\.utils/org.apache.maven.shared.utils/g' \
       -e 's/org\.apache\.maven\.surefire\.shared\.lang3/org.apache.commons.lang3/g' \
    "$platform"/src/main/java/org/apache/maven/surefire/junitplatform/*.java
%pom_add_dep org.apache.maven.shared:maven-shared-utils "$platform"
%pom_add_dep org.apache.commons:commons-lang3 "$platform"

provider=surefire-providers/surefire-testng
utils=surefire-providers/surefire-testng-utils
grouper=surefire-grouper

# Match the system libraries used by the installed Surefire release.
sed -i 's/org\.apache\.maven\.surefire\.shared\.utils/org.apache.maven.shared.utils/g' \
    "$provider"/src/main/java/org/apache/maven/surefire/testng/*.java
%pom_add_dep org.apache.maven.shared:maven-shared-utils "$provider"
# Surefire checks TestNG's version numerically when selecting a provider.
testng_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.testng:testng)')"
for module in "$provider" "$utils"; do
    %pom_change_dep org.testng:testng "org.testng:testng:$testng_version:provided" "$module"
    %pom_xpath_remove "pom:dependency[pom:artifactId='testng']/pom:classifier" "$module"
done

%pom_remove_plugin org.apache.rat:apache-rat-plugin
%pom_remove_plugin org.codehaus.mojo:animal-sniffer-maven-plugin
%pom_remove_plugin -r org.jacoco:jacoco-maven-plugin
%pom_remove_plugin org.javacc.plugin:javacc-maven-plugin "$grouper"

# Run the upstream JUnit tests with the already installed JUnit 4 provider.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:dependencies" surefire-providers
junit_provider='<dependencies><dependency>
    <groupId>org.apache.maven.surefire</groupId><artifactId>surefire-junit4</artifactId>
    <version>%{version}</version>
</dependency></dependencies>'
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']" "$junit_provider" "$platform"
for module in "$grouper" "$utils" "$provider"; do
    %pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:dependencies" "$module"
    %pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']" "$junit_provider" "$module"
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

install -Dpm 0644 LICENSE "$platform/src/main/resources/META-INF/LICENSE"
install -Dpm 0644 NOTICE "$platform/src/main/resources/META-INF/NOTICE"
%pom_remove_dep org.powermock:powermock-reflect "$provider" "$platform"
%pom_change_dep org.hamcrest:hamcrest-library org.hamcrest:hamcrest:any:test

%if %{without mocking_tests}
%pom_remove_dep org.mockito:mockito-core "$platform"
sed -i "s|<include>\*\*/JUnit47SuiteTest.java</include>|<include>**/TestPlanScannerFilterTest.java</include>|" "$platform/pom.xml"
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:artifactId='assertj-core']"
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin "$platform" \
    '<configuration><testExcludes><testExclude>**/TestMethodFilterTest.java</testExclude><testExclude>**/JUnitPlatformProviderTest.java</testExclude><testExclude>**/RunListenerAdapterTest.java</testExclude><testExclude>**/JUnit47SuiteTest.java</testExclude></testExcludes></configuration>'
%pom_remove_dep org.mockito:mockito-core "$provider"
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin "$provider" \
    '<configuration><testExcludes><testExclude>**/TestNGReporterTest.java</testExclude></testExcludes></configuration>'
%endif

%mvn_package :surefire-junit-platform junit5
%mvn_file :surefire-junit-platform maven-surefire-provider-junit5/surefire-junit-platform
for module in surefire-grouper surefire-testng-utils surefire-testng; do
    %mvn_package ":$module" testng
    %mvn_file ":$module" "maven-surefire-provider-testng/$module"
done

%build -p
# Generate the group expression parser from its upstream JavaCC grammar.
parser_dir=surefire-grouper/src/main/java/org/apache/maven/surefire/group/parse
mkdir -p "$parser_dir"
javacc -OUTPUT_DIRECTORY="$parser_dir" surefire-grouper/src/main/javacc/category-expression.jj

%files junit5 -f .mfiles-junit5
%doc README.md
%license LICENSE NOTICE

%files testng -f .mfiles-testng
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
