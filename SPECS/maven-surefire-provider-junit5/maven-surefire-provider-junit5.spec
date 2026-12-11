# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Enable the tests that need Mockito and AssertJ once both are available.
%bcond mocking_tests 0

Name:           maven-surefire-provider-junit5
Version:        3.2.2
Release:        %autorelease
Summary:        JUnit Platform provider for Maven Surefire
License:        Apache-2.0
URL:            https://maven.apache.org/surefire/
VCS:            git:https://github.com/apache/maven-surefire.git
#!RemoteAsset:  sha256:12fa2c1f9bcb3563547bb077a5e07c75ef3cd4942b23761ead395026c9f80ac3
Source0:        https://archive.apache.org/dist/maven/surefire/surefire-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

# Stage 2 already supplies the core Surefire artifacts from this release.
BuildOption(build):  -j -- -pl :surefire-junit-platform -Djacoco.agent=

# Keep the JUnit 4 tests with standard reflection under the distribution JDK.
# https://github.com/powermock/powermock/issues/783
Patch0:         2000-keep-platform-provider-tests-without-powermock.patch

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:common-java5) = %{version}
BuildRequires:  mvn(org.apache.maven.surefire:surefire-api) = %{version}
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4) = %{version}
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:40)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  unzip
%if %{with mocking_tests}
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

%description
The Maven Surefire JUnit Platform provider discovers and runs JUnit 5
tests. It uses the Surefire API and common libraries of the same version.

%prep
%autosetup -n surefire-%{version} -p1

# Built against the unshaded libraries used by the installed Surefire release.
provider=surefire-providers/surefire-junit-platform
sed -i -e 's/org\.apache\.maven\.surefire\.shared\.utils/org.apache.maven.shared.utils/g' \
       -e 's/org\.apache\.maven\.surefire\.shared\.lang3/org.apache.commons.lang3/g' \
    "$provider"/src/main/java/org/apache/maven/surefire/junitplatform/*.java
%pom_add_dep org.apache.maven.shared:maven-shared-utils:3.4.2 "$provider"
%pom_add_dep org.apache.commons:commons-lang3:3.19.0 "$provider"

%pom_remove_plugin org.apache.rat:apache-rat-plugin
%pom_remove_plugin org.codehaus.mojo:animal-sniffer-maven-plugin
%pom_remove_plugin -r org.jacoco:jacoco-maven-plugin
%pom_remove_dep org.powermock:powermock-reflect "$provider"
%pom_change_dep org.hamcrest:hamcrest-library org.hamcrest:hamcrest:3.0:test

%if %{without mocking_tests}
%pom_remove_dep org.mockito:mockito-core "$provider"
sed -i "s|<include>\*\*/JUnit47SuiteTest.java</include>|<include>**/TestPlanScannerFilterTest.java</include>|" "$provider/pom.xml"
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:artifactId='assertj-core']"
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin "$provider" \
    '<configuration><testExcludes><testExclude>**/TestMethodFilterTest.java</testExclude><testExclude>**/JUnitPlatformProviderTest.java</testExclude><testExclude>**/RunListenerAdapterTest.java</testExclude><testExclude>**/JUnit47SuiteTest.java</testExclude></testExcludes></configuration>'
%endif

# The provider's own test suite uses JUnit 4. Use the installed JUnit 4
# runner so the tests can run before the new JUnit Platform runner is packaged.
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:dependencies" surefire-providers
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']" \
    '<dependencies><dependency><groupId>org.apache.maven.surefire</groupId><artifactId>surefire-junit4</artifactId><version>%{version}</version></dependency></dependencies>' "$provider"
install -Dpm 0644 LICENSE "$provider/src/main/resources/META-INF/LICENSE"
install -Dpm 0644 NOTICE "$provider/src/main/resources/META-INF/NOTICE"

%check
provider=surefire-providers/surefire-junit-platform
jar tf "$provider/target/surefire-junit-platform-%{version}.jar" > "$provider/target/jar-contents"
grep -Fx 'META-INF/services/org.apache.maven.surefire.api.provider.SurefireProvider' "$provider/target/jar-contents"
test -n "$(find "$provider/target/surefire-reports" -name 'TEST-*.xml' -print -quit)"

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
