# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This plugin is required by the normal Maven test lifecycle.
%bcond bootstrap 1

Name:           maven-surefire
Version:        3.2.2
Release:        %autorelease
Summary:        Test execution framework for Maven
License:        Apache-2.0
URL:            https://maven.apache.org/surefire/
#!RemoteAsset:  sha256:12fa2c1f9bcb3563547bb077a5e07c75ef3cd4942b23761ead395026c9f80ac3
Source0:        https://archive.apache.org/dist/maven/surefire/surefire-%{version}-source-release.zip
BuildArch:      noarch
# Fedora downstream compatibility with the packaged TestNG API.
# https://src.fedoraproject.org/rpms/maven-surefire/blob/rawhide/f/0001-Port-to-TestNG-7.4.0.patch
Patch0:         2000-port-to-testng-7.4.0.patch
# Fedora downstream patch for running tests with an unshaded JUnit provider.
# https://src.fedoraproject.org/rpms/maven-surefire/blob/rawhide/f/0002-Disable-JUnit-4.8-test-grouping.patch
Patch1:         2001-disable-junit48-grouping.patch
# JPB downstream patch to use the original packages of shared libraries.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/maven-surefire/0003-Unshade-dependencies.patch
Patch2:         2002-unshade-dependencies.patch
# Downstream fix for Surefire's override after unshading Maven Shared Utils.
# https://github.com/apache/maven-shared-utils/blob/maven-shared-utils-3.4.2/src/main/java/org/apache/maven/shared/utils/cli/Commandline.java
Patch3:         2003-preserve-fork-environment-exclusions.patch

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
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-java)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.powermock:powermock-api-mockito2)
BuildRequires:  mvn(org.powermock:powermock-core)
BuildRequires:  mvn(org.powermock:powermock-module-junit4)
BuildRequires:  mvn(org.powermock:powermock-reflect)
BuildRequires:  mvn(org.testng:testng)
%endif

# The forked test runner uses ps to track the parent Maven process.
Requires:       procps-ng

%description
Surefire provides the APIs and process launcher used by the Maven test
lifecycle to select, execute, and report tests.

%package plugin
Summary:        Maven plugin for running unit tests
Requires:       (%{name}-provider-junit = %{version}-%{release} if junit)
Requires:       (%{name}-provider-junit5 = %{version}-%{release} if junit5)
Requires:       (%{name}-provider-testng = %{version}-%{release} if testng)

%description plugin
The Maven Surefire Plugin runs tests during the test phase of a Maven build.

%package provider-junit
Summary:        JUnit provider for Maven Surefire

%description provider-junit
The JUnit provider runs JUnit 3 and JUnit 4 tests through Surefire.

%package provider-junit5
Summary:        JUnit Platform provider for Maven Surefire

%description provider-junit5
The JUnit Platform provider runs JUnit 5 tests through Surefire.

%package provider-testng
Summary:        TestNG provider for Maven Surefire

%description provider-testng
The TestNG provider runs TestNG tests through Surefire.

%package -n maven-failsafe-plugin
Summary:        Maven plugin for running integration tests

%description -n maven-failsafe-plugin
The Maven Failsafe Plugin runs integration tests and reports their results
after the post-integration-test phase.

%prep
%autosetup -n surefire-%{version} -p1

# Nested integration builds use separate Maven distributions and binary fixtures.
%pom_disable_module surefire-its
rm -r surefire-its

# Use system libraries in place of private shaded copies.
%pom_disable_module surefire-shared-utils
%pom_disable_module surefire-shadefire
%pom_remove_dep -r :surefire-shared-utils
%pom_remove_dep -r :surefire-shadefire
%pom_add_dep commons-io:commons-io:2.15.1
%pom_add_dep org.apache.commons:commons-lang3:3.14.0
%pom_add_dep org.apache.commons:commons-compress:1.26.0
%pom_add_dep org.apache.maven.shared:maven-shared-utils:3.4.2

%pom_remove_dep org.junit:junit-bom
%pom_remove_dep -r org.jacoco:org.jacoco.agent
%if %{with bootstrap}
# This fixture requires JCIP and its thread-pool tests block under the bootstrap runner.
%pom_remove_dep :jcip-annotations surefire-providers/surefire-junit47
rm surefire-providers/surefire-junit47/src/test/java/org/apache/maven/surefire/junitcore/pc/ParallelComputerBuilderTest.java
sed -i '/ParallelComputerBuilderTest/d' \
    surefire-providers/surefire-junit47/src/test/java/org/apache/maven/surefire/junitcore/JUnit47SuiteTest.java
%endif
%pom_disable_module surefire-grouper
%pom_remove_dep :surefire-grouper surefire-providers/common-junit48
rm surefire-providers/common-junit48/src/test/java/org/apache/maven/surefire/common/junit48/{FilterFactoryTest,GroupMatcherCategoryFilter*Test}.java
sed -i '/FilterFactoryTest/d' \
    surefire-providers/common-junit48/src/test/java/org/apache/maven/surefire/common/junit48/JUnit4SuiteTest.java
%pom_xpath_remove "pom:execution[starts-with(pom:id, 'junit-4.')]" surefire-providers/common-junit48
%pom_remove_dep :surefire-grouper surefire-providers/surefire-testng-utils
rm surefire-providers/common-junit48/src/main/java/org/apache/maven/surefire/common/junit48/{FilterFactory,GroupMatcherCategoryFilter}.java
rm surefire-providers/surefire-testng-utils/src/main/java/org/apache/maven/surefire/testng/utils/GroupMatcherMethodSelector.java

%pom_disable_module maven-surefire-report-plugin
%pom_disable_module surefire-report-parser
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin :maven-assembly-plugin maven-surefire-plugin
%pom_remove_dep -r ::::site-source

%if %{with bootstrap}
# The bootstrap repository omits PowerMock and its test-only dependencies.
%pom_remove_dep -r org.powermock:
find . -type f -path '*/src/test/java/*.java' \
    -exec grep -q 'org\.powermock\.' {} \; -delete
sed -i '/AbstractStreamDecoderTest/d; /ChannelsReaderTest/d' \
    surefire-api/src/test/java/org/apache/maven/JUnit4SuiteTest.java
sed -i '/PpidCheckerTest/d; /SystemUtilsTest/d; /ForkedBooter.*Test/d' \
    surefire-booter/src/test/java/org/apache/maven/surefire/booter/JUnit4SuiteTest.java
# Run the remaining tests directly after omitting the PowerMock fixtures.
%pom_xpath_remove "pom:include[text()='**/JUnit4SuiteTest.java']" maven-surefire-common
rm maven-surefire-common/src/test/java/org/apache/maven/surefire/JUnit4SuiteTest.java
sed -i '/JUnitPlatformProviderTest/d; /RunListenerAdapterTest/d' \
    surefire-providers/surefire-junit-platform/src/test/java/org/apache/maven/surefire/junitplatform/JUnit47SuiteTest.java
# The compatibility fixture implements the older TestNG method interface.
rm surefire-providers/surefire-testng-utils/src/test/java/testng/utils/MethodSelectorTest.java
sed -i '/All supported TestNG options are passed/,+5c\ * TestNG options are converted to the types expected by the configuration API.' \
    surefire-providers/surefire-testng/src/main/java/org/apache/maven/surefire/testng/conf/TestNGMapConfigurator.java
sed -i 's/org\.apache\.maven\.surefire\.shared\.utils\.cli/org.apache.maven.shared.utils.cli/g' \
    maven-surefire-common/src/test/java/org/apache/maven/plugin/surefire/booterclient/ForkConfigurationTest.java

# The bootstrap connector uses Maven 4's resolver and its test environment may omit JAVA_HOME.
sed -i '/void testResolveArtifact(/i\    @org.junit.Ignore("Uses a Maven 3 resolver request mock")' \
    maven-surefire-common/src/test/java/org/apache/maven/plugin/surefire/SurefireDependencyResolverTest.java
sed -i '/void testLocateTestClassesFromArtifactWithClassifier(/i\    @org.junit.Ignore("Uses the Maven 3 test artifact setup")' \
    maven-surefire-common/src/test/java/org/apache/maven/plugin/surefire/util/DependenciesScannerTest.java
# Retain the tests with the JUnit 4.13 API available in the bootstrap repository.
sed -i 's/Request.classes("abc", /Request.classes(/' \
    surefire-providers/common-junit4/src/test/java/org/apache/maven/surefire/common/junit4/JUnit4RunListenerTest.java
sed -i -e 's/org.junit.internal.runners.InitializationError/org.junit.runners.model.InitializationError/' \
    -e 's/super(klass);/super(klass, new Class<?>[0]);/' \
    surefire-providers/common-junit4/src/test/java/org/apache/maven/surefire/junit4/JUnit4TestCheckerTest.java
sed -i '/public void testCreateDescription()/,/^    }/ {
    /JUnit 4 description does not get annotations/d
    s/assertNull(annotatedIgnore);/assertEquals(ignore, annotatedIgnore);/
}' \
    surefire-providers/common-junit4/src/test/java/org/apache/maven/surefire/common/junit4/JUnit4Reflector40Test.java
%endif

%mvn_package ':*surefire-plugin*' surefire-plugin
%mvn_package ':*junit-platform*' junit5
%mvn_package ':*{junit,testng,failsafe-plugin}*' @1
%mvn_package ':*tests*' __noinstall

%build
export JAVA_HOME=%{java_home}
# Tests can run without the JaCoCo agent in the offline build.
%mvn_build -j -- -Djacoco.agent=

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%files plugin -f .mfiles-surefire-plugin

%files provider-junit -f .mfiles-junit

%files provider-junit5 -f .mfiles-junit5

%files provider-testng -f .mfiles-testng

%files -n maven-failsafe-plugin -f .mfiles-failsafe-plugin

%changelog
%autochangelog
