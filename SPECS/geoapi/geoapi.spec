# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           geoapi
Version:        3.0.2
Release:        %autorelease
Summary:        Java interfaces for geospatial standards
License:        OGC-1.0
URL:            https://github.com/opengeospatial/geoapi
VCS:            git:https://github.com/opengeospatial/geoapi.git
#!RemoteAsset:  sha256:6fa5161d24e683e03dc1d310f1dd3efd083232b774569b6a9945f3a6d657a08c
Source0:        https://codeload.github.com/opengeospatial/geoapi/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.measure:unit-api)

%description
GeoAPI defines Java interfaces for geographic metadata, coordinate
reference systems, coordinate operations and geometry. The API uses
the standard units of measurement module.

%prep
%autosetup

%build
# Compile the interfaces and the JPMS descriptor together, including the
# pending interfaces referenced by the published API.
mkdir classes
find geoapi/src/main/java geoapi/src/main/java9 geoapi/src/pending/java \
    -name '*.java' | sort > sources
javac -encoding UTF-8 --release 9 --module-path "$(xmvn-resolve javax.measure:unit-api)" \
    -d classes @sources
jar --create --file %{name}.jar -C classes . -C geoapi/src/main/resources .
%mvn_artifact -Dtype=pom pom.xml
%mvn_artifact geoapi/pom.xml %{name}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
