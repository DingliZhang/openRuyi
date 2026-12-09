# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reactive-streams
Version:        1.0.4
Release:        %autorelease
Summary:        Reactive Streams API for the JVM
License:        MIT-0
URL:            https://www.reactive-streams.org/
#!RemoteAsset:  sha256:5a7a36ae9536698c434ebe119feb374d721210fee68eb821a37ef3859b64b708
Source0:        https://maven.aliyun.com/repository/central/org/reactivestreams/reactive-streams/%{version}/reactive-streams-%{version}-sources.jar
Source1:        LICENSE
Source2:        reactive-streams.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Reactive Streams API interfaces for the JVM.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/reactive-streams.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/reactive-streams.jar

%install
%mvn_install

%check
jar tf target/reactive-streams.jar | grep -Fx 'org/reactivestreams/Publisher.class'
jar tf target/reactive-streams.jar | grep -Fx 'org/reactivestreams/FlowAdapters.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
