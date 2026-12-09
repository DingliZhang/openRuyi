# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           agrona
Version:        1.22.0
Release:        %autorelease
Summary:        High-performance primitives and buffers for the JVM
License:        Apache-2.0
URL:            https://github.com/aeron-io/agrona
VCS:            git:https://github.com/aeron-io/agrona.git
#!RemoteAsset:  sha256:889f35e6a9acae7b60175ab7e9a075800869545d47b211f47f9abcc2a2347d6f
Source0:        https://maven.aliyun.com/repository/central/org/agrona/agrona/%{version}/agrona-%{version}-sources.jar
Source1:        LICENSE
Source2:        agrona.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Agrona provides high-performance primitives, collections, and buffer utilities
for the JVM. This package is used by the Apache Pekko remote runtime.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/agrona.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/agrona.jar

%install
%mvn_install

%check
jar tf target/agrona.jar | grep -Fx 'org/agrona/DirectBuffer.class'
jar tf target/agrona.jar | grep -Fx 'org/agrona/concurrent/ManyToOneConcurrentArrayQueue.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
