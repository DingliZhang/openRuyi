# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           plexus-xml
Version:        3.0.1
Release:        %autorelease
Summary:        Plexus XML processing utilities
License:        Apache-2.0
URL:            https://github.com/codehaus-plexus/plexus-xml
#!RemoteAsset:  sha256:dc04615c78e6ae256e56b1caab3f9baec9d20d4ada562c0b6c3719aa740a7986
Source0:        https://github.com/codehaus-plexus/plexus-xml/archive/refs/tags/plexus-xml-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif

%description
Plexus XML processing utilities.

%prep
%autosetup -n plexus-xml-plexus-xml-%{version} -p1

# The microbenchmarks use JMH, which is outside the toolchain.
%pom_remove_dep org.openjdk.jmh:
rm src/test/java/org/codehaus/plexus/util/xml/Xpp3DomPerfTest.java \
    src/test/java/org/codehaus/plexus/util/xml/pull/MXParserPerfTest.java

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
