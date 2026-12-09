# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Bootstrap the Plexus component metadata generator.
%bcond bootstrap 1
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

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
%endif
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
Plexus I18N supplies locale selection, resource bundle lookup, and
internationalized message formatting to Maven plugins.

%prep
%autosetup -n %{name}-%{name}-%{upstream_version}
cp -p %{SOURCE1} LICENSE-2.0.txt

%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.codehaus.plexus</groupId>'
%pom_remove_plugin :plexus-maven-plugin
%pom_remove_plugin :maven-compiler-plugin
%pom_add_dep org.codehaus.plexus:plexus-container-default:2.1.0
%pom_add_plugin org.codehaus.plexus:plexus-component-metadata:2.1.1 . \
    '<executions><execution><goals><goal>generate-metadata</goal></goals></execution></executions>'

%build
%mvn_build -j -f -- -Dmaven.compiler.source=8 -Dmaven.compiler.target=8

%install
%mvn_install

%check
jar tf target/%{name}-%{upstream_version}.jar > jar-contents
grep -Fx 'META-INF/plexus/components.xml' jar-contents

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
