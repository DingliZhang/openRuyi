# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-logmanager
Version:        3.2.2.Final
Release:        %autorelease
Summary:        Extensible Java logging manager for JBoss
License:        Apache-2.0
URL:            https://github.com/jboss-logging/jboss-logmanager
VCS:            git:https://github.com/jboss-logging/jboss-logmanager.git
#!RemoteAsset:  sha256:d0ecb426b5df4dd4107b7aa7237fe6ca5410b18d113a139a91dd25cda5010b8a
Source0:        https://codeload.github.com/jboss-logging/jboss-logmanager/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.smallrye.common:smallrye-common-bom:pom:)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-constraint)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-cpu)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-expression)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-net)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-os)
BuildRequires:  mvn(io.smallrye.common:smallrye-common-ref)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.parsson:parsson)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.modules:jboss-modules)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)
BuildRequires:  mvn(org.junit:junit-bom:pom:6.1.3)

%description
JBoss LogManager extends java.util.logging with isolated logging contexts,
handlers, filters and structured formatters.

%prep
%autosetup -n jboss-logmanager-%{version}
%pom_xpath_set pom:properties/pom:version.org.junit 6.1.3
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :impsort-maven-plugin
%pom_remove_plugin :exec-maven-plugin
%pom_remove_plugin :maven-failsafe-plugin

# Mirror the module descriptor for class path consumers. The upstream
# generator excludes the module-only java.util.logging.LogManager provider.
%pom_remove_plugin :module-services-plugin
services=src/main/resources/META-INF/services
mkdir -p "$services"
echo org.jboss.logmanager.JBossLoggerFinder > "$services/java.lang.System\$LoggerFinder"
echo org.jboss.logmanager.configuration.DefaultConfiguratorFactory > "$services/org.jboss.logmanager.ConfiguratorFactory"

%files -f .mfiles
%doc README.adoc
%license LICENSE.txt

%changelog
%autochangelog
