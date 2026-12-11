# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# First supply the XMLUnit test libraries required to build Maven Shade.
%bcond test_libraries_only 1

Name:           xmlunit
Version:        2.11.0
Release:        %autorelease
Summary:        Java XML comparison and validation libraries
License:        Apache-2.0
URL:            https://www.xmlunit.org/
VCS:            git:https://github.com/xmlunit/xmlunit.git
#!RemoteAsset:  sha256:a38285179e533a49ea8fe4e35293dcc0f9839f3a3b8d3e96da3ac89227bc36c9
Source0:        https://github.com/xmlunit/xmlunit/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

%if %{with test_libraries_only}
BuildOption(build):  -j -- -pl :xmlunit-bom,:xmlunit-legacy,:xmlunit-matchers -am -Dmaven.compile.source=8 -Dmaven.compile.target=8
%else
BuildOption(build):  -j -- -Dmaven.compile.source=8 -Dmaven.compile.target=8
%endif

BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.hamcrest:hamcrest-core)
BuildRequires:  mvn(org.mockito:mockito-core)
%if %{without test_libraries_only}
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.assertj:assertj-core)
%endif

%description
XMLUnit provides XML comparison, XPath assertions, and markup validation
for Java tests. It includes the original XMLUnit API used by older test
suites and the Hamcrest matchers.

%prep
%autosetup

# The source release has no Git metadata. Omit release report generation.
%pom_remove_plugin org.codehaus.mojo:buildnumber-maven-plugin
%pom_remove_plugin -r org.cyclonedx:cyclonedx-maven-plugin
%pom_xpath_remove -rf pom:X-Git-Hash

%if %{with test_libraries_only}
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_remove_plugin -r org.apache.maven.plugins:maven-shade-plugin
%pom_xpath_remove -rf pom:manifestFile
%endif

%pom_change_dep -r org.hamcrest:hamcrest-library org.hamcrest:hamcrest:3.0:test
%mvn_compat_version org.xmlunit:xmlunit-bom %{version}

%check
jar tf xmlunit-legacy/target/xmlunit-legacy-%{version}.jar > xmlunit-legacy/target/jar-contents
grep -Fx 'org/custommonkey/xmlunit/XMLUnit.class' xmlunit-legacy/target/jar-contents
test -n "$(find xmlunit-legacy/target/surefire-reports -name 'TEST-*.xml' -print -quit)"
test -n "$(find xmlunit-core/target/surefire-reports -name 'TEST-*.xml' -print -quit)"
%if %{without test_libraries_only}
test -f xmlunit-legacy/target/xmlunit-legacy-%{version}-sumo.jar
%endif

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
