# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jboss-logmanager
Version:        2.1.9.Final
Release:        %autorelease
Summary:        Extensible Java logging manager for JBoss
License:        Apache-2.0
URL:            https://github.com/jboss-logging/jboss-logmanager
VCS:            git:https://github.com/jboss-logging/jboss-logmanager.git
#!RemoteAsset:  sha256:26a72d5d6efc2d39df6d492f04494d1cf5951b50513c555d72e7350ed7c2f500
Source0:        https://codeload.github.com/jboss-logging/jboss-logmanager/tar.gz/refs/tags/%{version}#/jboss-logmanager-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.json:javax.json-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.glassfish:javax.json)
BuildRequires:  mvn(org.jboss.modules:jboss-modules)
BuildRequires:  mvn(org.jboss:jboss-parent:pom:)

%description
JBoss LogManager extends java.util.logging with isolated logging contexts,
handlers, filters and structured formatters.

%prep
%autosetup
%pom_remove_plugin :maven-source-plugin
# JBoss Modules 2 accepts the module name directly.
sed -i -e '/^import org.jboss.modules.ModuleIdentifier;$/d' \
    -e 's/ModuleIdentifier.fromString(moduleName)/moduleName/' \
    src/main/java/org/jboss/logmanager/config/AbstractPropertyConfiguration.java

# This upstream release has self-contained host and process helpers. Keep
# them private so they cannot shadow wildfly-common on the class path.
base=src/main/java/org
mv "$base/wildfly/common" "$base/jboss/logmanager/internal"
find "$base/jboss/logmanager" -name '*.java' -exec sed -i \
    's/org\.wildfly\.common\./org.jboss.logmanager.internal./g' {} +
%pom_xpath_set pom:Export-Package '!org.jboss.logmanager.internal.*,org.jboss.logmanager.*;version=${project.version}'

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
