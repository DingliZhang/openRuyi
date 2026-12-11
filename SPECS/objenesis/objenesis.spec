# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The TCK uses a shaded executable plus an OSGi integration test.
%bcond tck 0

Name:           objenesis
Version:        3.4
Release:        %autorelease
Summary:        Object instantiation without constructors
License:        Apache-2.0
URL:            https://objenesis.org/
VCS:            git:https://github.com/easymock/objenesis.git
#!RemoteAsset:  sha256:c59440d14e24274396f3722170695e03864a213719bc1362f46060d99266a9f8
Source0:        https://github.com/easymock/objenesis/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -- -Djunit5.version=5.9.3
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit:junit-bom:pom:5.9.3)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
%if %{with tck}
BuildRequires:  mvn(org.apache.felix:org.apache.felix.framework)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
%endif

%description
Objenesis creates object instances without invoking their constructors. It
is used by test mocking and serialization frameworks.

%prep
%autosetup
# The 3.4 release kept a snapshot parent version in the JPMS test module.
%pom_xpath_set pom:project/pom:parent/pom:version %{version} module-test
%if %{without tck}
%pom_disable_module tck
%endif

# Build the supported Java artifacts and run their tests without the
# publishing, source-review, or website tooling from the release workflow.
%pom_remove_plugin -r com.keyboardsamurais.maven:maven-timestamp-plugin
%pom_remove_plugin -r com.mycila:license-maven-plugin
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-remote-resources-plugin
%pom_remove_plugin -r org.sonatype.plugins:nexus-staging-maven-plugin
%pom_remove_plugin -r org.gaul:modernizer-maven-plugin
%pom_xpath_remove 'pom:project/pom:build/pom:extensions'

# Keep the original automatic module names until Maven Bundle is available.
%pom_remove_plugin -r org.apache.felix:maven-bundle-plugin
%pom_xpath_remove -r 'pom:archive/pom:manifestFile'
for module in main exotic test; do
    install -Dpm 0644 LICENSE.txt "$module/src/main/resources/META-INF/LICENSE.txt"
done

%mvn_package :objenesis-module-test __noinstall

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
