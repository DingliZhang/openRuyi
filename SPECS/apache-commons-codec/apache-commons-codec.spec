# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

Name:           apache-commons-codec
Version:        1.23.0
Release:        %autorelease
Summary:        Common Java encoding and decoding APIs
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-codec/
VCS:            git:https://github.com/apache/commons-codec.git
#!RemoteAsset:  sha256:24283dd892485465d6988a2e8ff5d6ea36ea8d35bff4afa07dfef20b8557939c
Source0:        https://archive.apache.org/dist/commons/codec/source/commons-codec-%{version}-src.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
%endif

%description
Common Java encoding and decoding APIs.

%prep
%autosetup -n commons-codec-%{version}-src
# Only the key length test uses JUnit Pioneer to override system properties.
%pom_remove_dep org.junit-pioneer:junit-pioneer
rm src/test/java/org/apache/commons/codec/digest/Sha2CryptKeyLengthTest.java

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
