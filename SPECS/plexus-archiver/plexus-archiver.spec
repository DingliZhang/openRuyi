# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1

Name:           plexus-archiver
Version:        4.16.1
Release:        %autorelease
Summary:        Archive handling library for Plexus
License:        Apache-2.0
URL:            https://codehaus-plexus.github.io/plexus-archiver
VCS:            git:https://github.com/codehaus-plexus/plexus-archiver.git
#!RemoteAsset:  sha256:1c1392f4228672c3e98c19ed822262d996237b3edfb014dc2be73df72ee1b597
Source0:        https://github.com/codehaus-plexus/plexus-archiver/archive/refs/tags/plexus-archiver-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
# The bootstrap Commons Compress library omits Zstandard.
Patch2002:      2002-bootstrap-without-zstandard.patch
%endif

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
# The Zstd adapters use classes absent from the bootstrap Commons Compress JAR.
BuildRequires:  apache-commons-compress(zstd)
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.tukaani:xz)
Requires:       apache-commons-compress(zstd)
%endif

%description
Provides APIs for creating and reading archives in Java tools.

%prep
%autosetup -n plexus-archiver-plexus-archiver-%{version} -p1

%if %{with bootstrap}
%pom_remove_dep com.github.luben:zstd-jni
rm -r src/main/java/org/codehaus/plexus/archiver/zstd
find src -type f -iname '*zstd*.java' -delete
%endif

%build
%mvn_build -j -f

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
