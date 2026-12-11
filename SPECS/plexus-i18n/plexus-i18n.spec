# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 1.0-beta-10

Name:           plexus-i18n
Version:        1.0~beta10
Release:        %autorelease
Summary:        Internationalization component for Plexus
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-i18n
VCS:            git:https://github.com/codehaus-plexus/plexus-i18n.git
#!RemoteAsset:  sha256:bdfd72c4b0711cf210593b50c39fbf0c1f4738fa74988a0f03260919c4027f7e
Source0:        https://github.com/codehaus-plexus/%{name}/archive/refs/tags/%{name}-%{upstream_version}.tar.gz
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

# Downstream: include the component declarations in the Maven resources.
Patch2000:      2000-include-plexus-component-descriptor.patch

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
Plexus I18N supplies locale selection, resource bundle lookup, and
internationalized message formatting to Maven plugins.

%prep
%autosetup -n %{name}-%{name}-%{upstream_version} -p1
cp -p %{SOURCE1} LICENSE-2.0.txt

%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.codehaus.plexus</groupId>'
%pom_remove_plugin :plexus-maven-plugin
%pom_remove_plugin :maven-compiler-plugin
%pom_add_dep org.codehaus.plexus:plexus-container-default:2.1.0
%pom_add_dep junit:junit:4.13.2:test
%pom_add_dep com.google.inject:guice:5.1.0:test

%check
jar tf target/%{name}-%{upstream_version}.jar > jar-contents
grep -Fx 'META-INF/plexus/components.xml' jar-contents

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
