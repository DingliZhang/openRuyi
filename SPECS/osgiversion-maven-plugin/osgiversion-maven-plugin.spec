# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgiversion-maven-plugin
Version:        2.6.1
Release:        %autorelease
Summary:        GlassFish Maven plugin for computing OSGi versions
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://eclipse-ee4j.github.io/glassfish-hk2/
VCS:            git:https://github.com/eclipse-ee4j/glassfish-hk2.git
#!RemoteAsset:  sha256:a75ae6c18e2eac63f051ed08f834773bd78283d35ccb62ebe13f71980f3f0e81
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-hk2/tar.gz/refs/tags/%{version}#/glassfish-hk2-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.easymock:easymock)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)

%description
The HK2 version plugin converts Maven versions to OSGi bundle versions.
It sets the project.osgi.version property used to generate manifests.

%prep
%autosetup -n glassfish-hk2-%{version}
# Upstream keeps this plugin independent of the HK2 runtime.
%pom_xpath_remove "pom:project/pom:modules/pom:module[text()!='maven-plugins']"
%pom_xpath_remove "pom:project/pom:modules/pom:module[text()!='%{name}']" maven-plugins
# The system Maven and JDK meet the upstream minimum versions.
%pom_remove_plugin :maven-enforcer-plugin
# Felix maintains the org.apache.maven.shared.osgi converter in its bundle plugin.
%pom_change_dep org.apache.maven.shared:maven-osgi org.apache.felix:maven-bundle-plugin:any maven-plugins/%{name}
%pom_add_dep org.apache.maven:maven-core::provided maven-plugins/%{name}
%pom_add_dep org.codehaus.plexus:plexus-utils maven-plugins/%{name}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
