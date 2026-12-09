# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           commons-daemon
Version:        1.0.13
Release:        %autorelease
Summary:        Apache Commons Daemon Java API
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-daemon/
VCS:            git:https://github.com/apache/commons-daemon.git
#!RemoteAsset:  sha256:bb89656c3a75e098e122d6d97d01cf658ca3d703e57c0c2020f7fb8dc96d53ec
Source0:        %{maven_central_mirror}/commons-daemon/commons-daemon/%{version}/commons-daemon-%{version}-sources.jar
Source1:        commons-daemon.pom
Source2:        LICENSE
Source3:        NOTICE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Java API for invoking daemon lifecycle methods. The native launcher is outside
the scope of this Java-only package.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} commons-daemon.pom
cp -p %{SOURCE2} LICENSE
cp -p %{SOURCE3} NOTICE
%pom_remove_parent commons-daemon.pom
sed -i 's|<artifactId>commons-daemon</artifactId>|<groupId>commons-daemon</groupId>\n  <artifactId>commons-daemon</artifactId>|' commons-daemon.pom

%build
install -d target classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d classes @sources
cp -a META-INF classes/ 2>/dev/null || true
jar --create --file target/commons-daemon.jar -C classes .
%mvn_artifact commons-daemon.pom target/commons-daemon.jar

%install
%mvn_install

%check
jar tf target/commons-daemon.jar | grep -Fx 'org/apache/commons/daemon/Daemon.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
