# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-surefire-provider-testng
Version:        3.2.2
Release:        %autorelease
Summary:        TestNG provider for Maven Surefire
License:        Apache-2.0
URL:            https://maven.apache.org/surefire/
VCS:            git:https://github.com/apache/maven-surefire.git
#!RemoteAsset:  sha256:12fa2c1f9bcb3563547bb077a5e07c75ef3cd4942b23761ead395026c9f80ac3
Source0:        https://maven.aliyun.com/repository/central/org/apache/maven/surefire/surefire/%{version}/surefire-%{version}-source-release.zip
# Adapt the method selector test double to the installed TestNG interface.
# Downstream for https://github.com/apache/maven-surefire/blob/surefire-3.2.2/surefire-providers/surefire-testng-utils/src/test/java/testng/utils/MethodSelectorTest.java
Patch2000:      2000-use-testng-method-fixture-with-current-api.patch
# Keep version-specific legacy method calls with a modern compilation classpath.
# Downstream for https://github.com/apache/maven-surefire/tree/surefire-3.2.2/surefire-providers/surefire-testng
Patch2001:      2001-call-legacy-testng-setters-reflectively.patch
# Handle the TestNG reporter configuration class relocation.
# Downstream for https://github.com/apache/maven-surefire/blob/surefire-3.2.2/surefire-providers/surefire-testng/src/main/java/org/apache/maven/surefire/testng/conf/TestNGMapConfigurator.java
Patch2002:      2002-resolve-the-relocated-testng-reporter-config.patch

BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -pl :surefire-grouper,:surefire-testng-utils,:surefire-testng -Djacoco.agent=

BuildRequires:  javacc >= 7.0.12
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-surefire-plugin) = %{version}
BuildRequires:  mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:  mvn(org.apache.maven.surefire:common-java5) = %{version}
BuildRequires:  mvn(org.apache.maven.surefire:surefire-api) = %{version}
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4) = %{version}
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:40)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  mvn(org.testng:testng) >= 7.12.0
BuildRequires:  unzip

Requires:       mvn(org.apache.maven.plugins:maven-surefire-plugin) = %{version}

%description
The Maven Surefire TestNG provider discovers and runs TestNG tests. It
includes the upstream group expression parser and TestNG utility classes.

%prep
%autosetup -n surefire-%{version} -p1

provider=surefire-providers/surefire-testng
utils=surefire-providers/surefire-testng-utils
grouper=surefire-grouper

# Match the system libraries used by the installed Surefire release.
sed -i 's/org\.apache\.maven\.surefire\.shared\.utils/org.apache.maven.shared.utils/g' \
    "$provider"/src/main/java/org/apache/maven/surefire/testng/*.java
%pom_add_dep org.apache.maven.shared:maven-shared-utils:3.4.2 "$provider"
for module in "$provider" "$utils"; do
    %pom_change_dep org.testng:testng org.testng:testng:7.12.0:provided "$module"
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
for module in "$grouper" "$utils" "$provider"; do
    %pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:dependencies" "$module"
    %pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']" "$junit_provider" "$module"
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

# Reporter mocks need Mockito, AssertJ and PowerMock. The other tests use JUnit.
%pom_remove_dep org.mockito:mockito-core "$provider"
%pom_remove_dep org.powermock:powermock-reflect "$provider"
%pom_remove_dep org.assertj:assertj-core
%pom_remove_dep org.hamcrest:hamcrest-library
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin "$provider" \
    '<configuration><testExcludes><testExclude>**/TestNGReporterTest.java</testExclude></testExcludes></configuration>'

%build -p
# Generate the group expression parser from its upstream JavaCC grammar.
parser_dir=surefire-grouper/src/main/java/org/apache/maven/surefire/group/parse
mkdir -p "$parser_dir"
javacc -OUTPUT_DIRECTORY="$parser_dir" surefire-grouper/src/main/javacc/category-expression.jj

%check
provider=surefire-providers/surefire-testng
utils=surefire-providers/surefire-testng-utils
jar tf "$provider/target/surefire-testng-%{version}.jar" | grep -Fx 'META-INF/services/org.apache.maven.surefire.api.provider.SurefireProvider'
jar tf "$utils/target/surefire-testng-utils-%{version}.jar" | grep -Fx 'org/apache/maven/surefire/testng/utils/GroupMatcherMethodSelector.class'
jar tf surefire-grouper/target/surefire-grouper-%{version}.jar | grep -Fx 'org/apache/maven/surefire/group/parse/GroupMatcherParser.class'
for module in surefire-grouper "$utils" "$provider"; do
    test -n "$(find "$module/target/surefire-reports" -name 'TEST-*.xml' -print -quit)"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
