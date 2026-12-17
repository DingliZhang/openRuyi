# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# This library is in the Maven toolchain dependency closure.
%bcond bootstrap 1
%bcond tests 1

Name:           plexus-archiver
Version:        4.10.0
Release:        %autorelease
Summary:        Archive handling library for Plexus
License:        Apache-2.0
URL:            https://codehaus-plexus.github.io/plexus-archiver
VCS:            git:https://github.com/codehaus-plexus/plexus-archiver.git
#!RemoteAsset:  sha256:8b9611281dfb4e0fae306cbc46ef50a6eac104160d15e335eeec53e5a5567f3d
Source0:        https://github.com/codehaus-plexus/plexus-archiver/archive/refs/tags/plexus-archiver-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
# The bootstrap repository does not include Aircompressor.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/plexus-archiver/0001-Remove-support-for-snappy.patch
Patch0:         2000-remove-snappy-support.patch
# The bootstrap Commons Compress library omits Zstandard.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/plexus-archiver/0002-Remove-support-for-zstd.patch
Patch1:         2001-remove-zstd-support.patch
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
BuildRequires:  mvn(io.airlift:aircompressor)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.codehaus.plexus:plexus:pom:)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.tukaani:xz)
%if %{with tests}
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
%endif

Requires:       apache-commons-compress(zstd)
%endif

%description
Provides APIs for creating and reading archives in Java tools.

%prep
%autosetup -n plexus-archiver-plexus-archiver-%{version} -p1

%if %{with bootstrap}
%pom_remove_dep io.airlift:aircompressor
%pom_remove_dep com.github.luben:zstd-jni
rm -r src/main/java/org/codehaus/plexus/archiver/{snappy,zstd}
find src -type f \
    \( -iname '*snappy*.java' -o -iname '*zstd*.java' \) -delete
rm src/test/java/org/codehaus/plexus/archiver/manager/ArchiverManagerTest.java
%endif

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
