# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           junit-dataprovider
Version:        1.13.1
Release:        %autorelease
Summary:        Parameterized data provider runner for JUnit 4
License:        Apache-2.0
URL:            https://github.com/TNG/junit-dataprovider
VCS:            git:https://github.com/TNG/junit-dataprovider.git
#!RemoteAsset:  sha256:88505dd75258771536b83b55ce68f2027daaa16ea5e8b01052a7d9dbd9f70b8d
Source0:        https://codeload.github.com/TNG/junit-dataprovider/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:6a61ab27d65b63825fbe2f4ac1175087ec1cc7d1436e949bbac02ce25273e742
Source1:        https://maven.aliyun.com/repository/central/com/tngtech/java/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
This JUnit 4 runner supplies test arguments from Java methods or inline
tables and supports custom argument converters and test names.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
mv junit4/src .
cp -a src/integTest/java/. src/test/java/
# Surefire otherwise treats the upstream version range as JUnit 3.
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin . '
  <dependencies>
    <dependency>
      <groupId>org.apache.maven.surefire</groupId>
      <artifactId>surefire-junit4</artifactId>
      <version>SYSTEM</version>
    </dependency>
  </dependencies>'
%pom_add_dep com.github.spotbugs:spotbugs-annotations::test
%pom_add_dep org.assertj:assertj-core::test
%pom_add_dep org.mockito:mockito-core::test
# Use the current Mockito runner and generic list matcher.
find src/test/java -name '*.java' -exec sed -i \
    -e 's/org.mockito.runners.MockitoJUnitRunner/org.mockito.junit.MockitoJUnitRunner/g' \
    -e 's/anyListOf(FrameworkMethod.class)/anyList()/g;s/ArgumentMatchers.anyListOf/ArgumentMatchers.anyList/g' \
    -e 's/verifyZeroInteractions/verifyNoInteractions/g' {} +

# Preserve the array-of-rows assertion with AssertJ 3.
sed -i 's/assertThat(result).contains(new Object/assertThat((Object[]) result).contains(new Object/' \
    src/test/java/com/tngtech/java/junit/dataprovider/DataProvidersTest.java

%files -f .mfiles
%doc README.md
%license LICENSE.TXT

%changelog
%autochangelog
