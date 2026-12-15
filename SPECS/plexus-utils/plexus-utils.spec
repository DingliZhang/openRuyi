# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Both APIs are needed before maven-local is installable.
%bcond bootstrap 1
%global utils3_version 3.5.1
%global utils4_version 4.0.2

Name:           plexus-utils
Version:        %{utils3_version}
Release:        %autorelease
Summary:        Utility classes for Plexus
License:        Apache-1.1 AND Apache-2.0 AND xpp AND BSD-3-Clause AND LicenseRef-openRuyi-Public-Domain
URL:            https://codehaus-plexus.github.io/plexus-utils/
VCS:            git:https://github.com/codehaus-plexus/plexus-utils.git
#!RemoteAsset:  sha256:cb2b59f6c9c97ec39aec5d117dd480da34a5521978d9589e2098877dda940119
Source0:        https://github.com/codehaus-plexus/plexus-utils/archive/refs/tags/plexus-utils-%{utils3_version}.tar.gz
#!RemoteAsset:  sha256:30cd3fce310a8315db126485a5284770a6c39fa20a2e7eacdab776dc89286dde
Source1:        https://github.com/codehaus-plexus/plexus-utils/archive/refs/tags/plexus-utils-%{utils4_version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
%endif

%description
Plexus utilities for strings, files, streams, and XML.

%package -n plexus-utils4
Version:        %{utils4_version}
Summary:        Version 4 utility classes for Plexus
License:        Apache-1.1 AND Apache-2.0 AND BSD-3-Clause AND LicenseRef-openRuyi-Public-Domain

%description -n plexus-utils4
The Plexus Utils 4 API used by newer Maven plugins.

%prep
%autosetup -c -a 1 -n plexus-utils-%{utils3_version}
mv plexus-utils-plexus-utils-%{utils3_version} utils3
mv plexus-utils-plexus-utils-%{utils4_version} utils4

# Keep the two models in separate directories to scope the alias and versions.
pushd utils3
%pom_remove_dep org.openjdk.jmh:jmh-core
%pom_remove_dep org.openjdk.jmh:jmh-generator-annprocess
%mvn_alias : plexus:plexus-utils
popd

pushd utils4
%mvn_compat_version : %{utils4_version} 4.0.1
popd

%build
for api in utils3 utils4; do
    pushd "$api"
    %mvn_build -j -f
    popd
done

%install
pushd utils3
%mvn_install
popd

# Keep the XML metadata and Java paths used by existing consumers.
pushd utils4
%{?jpb_env} xmvn-install -R .xmvn-reactor -n plexus-utils4 -d "%{buildroot}"
popd

%files -f utils3/.mfiles
%license utils3/LICENSE.txt utils3/NOTICE.txt

%files -n plexus-utils4 -f utils4/.mfiles
%license utils4/LICENSE.txt utils4/NOTICE.txt

%changelog
%autochangelog
