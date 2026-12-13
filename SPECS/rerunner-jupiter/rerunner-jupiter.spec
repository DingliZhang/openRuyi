# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The 2.1.6 release commit has no matching Git tag.
%global commit 6443b2d92df58f28693df4aa7bd40cd26f79cd36

Name:           rerunner-jupiter
Version:        2.1.6
Release:        %autorelease
Summary:        JUnit Jupiter extension for retrying tests on selected exceptions
License:        Apache-2.0
URL:            https://github.com/artsok/rerunner-jupiter
VCS:            git:https://github.com/artsok/rerunner-jupiter.git
#!RemoteAsset:  sha256:d5e71991cf74f41fc30cadb42dae2d1d5b87cc5b6ddcffadc734f92b4930a496
Source0:        https://codeload.github.com/artsok/rerunner-jupiter/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
Patch2000:      2000-use-current-jupiter-invocation.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.junit.platform:junit-platform-runner)
BuildRequires:  mvn(org.mockito:mockito-core)

%description
Rerunner adds conditional repeated and parameterized tests to JUnit Jupiter.
A test can retry when it throws one of the exceptions selected by the author.

%prep
%autosetup -p1 -n %{name}-%{commit}
%pom_remove_plugin :nexus-staging-maven-plugin
%pom_xpath_remove "pom:profiles/pom:profile[pom:id='build-extras']"
# No source or test in this release uses Lombok.
%pom_remove_dep :lombok
%pom_remove_dep org.junit:junit-bom
for module in api engine params; do
    %pom_change_dep :junit-jupiter-$module org.junit.jupiter:junit-jupiter-$module:any
done
%pom_change_dep :junit-platform-runner org.junit.platform:junit-platform-runner:any

# JUnit 4 assertions on the test classpath make Surefire select its
# JUnit 4 provider. These tests use Jupiter and the Platform launcher.
%pom_xpath_inject "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']" '
  <dependencies>
    <dependency>
      <groupId>org.apache.maven.surefire</groupId>
      <artifactId>surefire-junit-platform</artifactId>
      <version>any</version>
    </dependency>
  </dependencies>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
