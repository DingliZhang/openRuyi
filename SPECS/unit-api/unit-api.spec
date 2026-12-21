# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           unit-api
Version:        2.2
Release:        %autorelease
Summary:        Java API for units of measurement
License:        BSD-3-Clause
URL:            https://github.com/unitsofmeasurement/unit-api
VCS:            git:https://github.com/unitsofmeasurement/unit-api.git
#!RemoteAsset:  sha256:f6d0be723b0c870fe29726e32954d6b8b4f2542686a29182e32ad235b3d3f61f
Source0:        https://codeload.github.com/unitsofmeasurement/unit-api/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
The Units of Measurement API defines quantities, units, conversion and
formatting services. It provides the java.measure module.

%prep
%autosetup
# The version comes from the release parent and there are no runtime dependencies.
%pom_remove_parent
%pom_xpath_inject /pom:project '<version>%{version}</version>'

%build
# Compile the modular implementation of ServiceProvider from the Java 9 tree.
mkdir classes
find src/main/java src/main/jdk9 -name '*.java' \
    ! -path 'src/main/java/javax/measure/spi/ServiceProvider.java' | sort > sources
javac -encoding UTF-8 --release 9 -d classes @sources
jar --create --file %{name}.jar -C classes .
%mvn_artifact pom.xml %{name}.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
