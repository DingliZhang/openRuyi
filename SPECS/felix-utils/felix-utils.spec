# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           felix-utils
Version:        1.6.0
Release:        %autorelease
Summary:        Utility classes for Apache Felix and OSGi
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:c3fcb0eb8c0526e62aea6f1f87b45c3c4dba72a03c01c70ad9cbb71f388b4e45
Source0:        https://codeload.github.com/apache/felix-dev/tar.gz/refs/tags/org.apache.felix.utils-%{version}#/org.apache.felix.utils-%{version}.tar.gz
# Compatibility with current typed OSGi Version and Filter methods.
Patch0:         2000-support-osgi-filter-r6.patch
Patch1:         2001-update-osgi-test-context.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:7)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.cm)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)

%description
Apache Felix Utils supplies OSGi version handling, manifest and filter
parsing, configuration utilities, and service tracking helpers.

%prep
%autosetup -n felix-dev-org.apache.felix.utils-%{version} -p1
%pom_xpath_set pom:project/pom:parent/pom:version 7
%pom_xpath_inject pom:project/pom:parent '<relativePath/>'
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :rat-maven-plugin
%pom_remove_plugin :maven-compiler-plugin
%pom_remove_dep org.osgi:org.osgi.compendium
%pom_add_dep org.osgi:org.osgi.service.cm:1.5.0
%pom_add_dep org.osgi:org.osgi.service.log:1.3.0
%pom_add_dep junit:junit:4.13.2:test

install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
install -Dpm 0644 NOTICE src/main/resources/META-INF/NOTICE

%check
test -n "$(find target/surefire-reports -name 'TEST-*.xml' -print -quit)"
jar tf target/org.apache.felix.utils-%{version}.jar > jar-contents
grep -Fx org/apache/felix/utils/manifest/Parser.class jar-contents
grep -Fx org/apache/felix/utils/version/VersionRange.class jar-contents

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
