# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           plexus-utils4
Version:        4.0.2
Release:        %autorelease
Summary:        Version 4 utility classes for Plexus
License:        Apache-1.1 AND Apache-2.0 AND BSD-3-Clause AND LicenseRef-openRuyi-Public-Domain
URL:            https://codehaus-plexus.github.io/plexus-utils/
#!RemoteAsset:  sha256:30cd3fce310a8315db126485a5284770a6c39fa20a2e7eacdab776dc89286dde
Source0:        https://github.com/codehaus-plexus/plexus-utils/archive/refs/tags/plexus-utils-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
%endif

%description
Provides the Plexus 4 utility APIs used by newer Maven plugins.

%prep
%autosetup -n plexus-utils-plexus-utils-%{version} -p1

# Keep version 4 artifacts coinstallable with Plexus Utils 3.
%mvn_compat_version : 4.0.2 4.0.1

# Exercise PATH lookup with a fixed command and output.
sed -i '/public void testExecuteBinaryOnPath()/,/^    }/ {
    /Maven startup script/d
    s/"mvn"/"echo"/g
    s/"-version"/"plexus-path-test"/
    s/"Apache Maven"/"plexus-path-test"/
    /out.contains( *"Maven home:"/d
    /out.contains( *"Java version:"/d
}' src/test/java/org/codehaus/plexus/util/cli/CommandlineTest.java

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
