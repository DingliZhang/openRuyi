# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sonatype-aether
Version:        1.11
Release:        %autorelease
Summary:        Sonatype repository system used by Maven 3.0
License:        Apache-2.0
URL:            https://github.com/sonatype/sonatype-aether
VCS:            git:https://github.com/sonatype/sonatype-aether.git
#!RemoteAsset:  sha256:dcf3a646cd22c4cf5cc3f3cd50d73c59e541bedaf1a77c595bd909b2e220f918
Source0:        https://codeload.github.com/sonatype/sonatype-aether/tar.gz/refs/tags/aether-%{version}#/%{name}-%{version}.tar.gz
Source1:        Apache-2.0.txt
BuildArch:      noarch
BuildSystem:    maven


BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Sonatype Aether is the Maven 3.0 repository system. It provides the original
API, service-provider interface, repository implementation, file and Wagon
connectors, utilities and test framework.

%prep
%autosetup -n sonatype-aether-aether-%{version}
%pom_remove_parent
# Maven 3.0 uses the file and Wagon connectors. The additional connector
# requires the legacy com.ning AsyncHttpClient, absent in the distribution.
%pom_disable_module aether-connector-asynchttpclient
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 8
install -pm 0644 %{SOURCE1} LICENSE
for module in aether-api aether-spi aether-util aether-impl aether-test-util aether-connector-file aether-connector-wagon; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
done

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
