# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-servlet-api
Version:        4.0.4
Release:        %autorelease
Summary:        Jakarta Servlet API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://projects.eclipse.org/projects/ee4j.servlet
VCS:            git:https://github.com/jakartaee/servlet.git
#!RemoteAsset:  sha256:0b2be174fddbb8dbae07b5189567183006dd4bb1c3eab00792a8995560acbcff
Source0:        https://maven.aliyun.com/repository/central/jakarta/servlet/jakarta.servlet-api/%{version}/jakarta.servlet-api-%{version}-sources.jar
#!RemoteAsset:  sha256:6e1f002892b81cbe0647019b150c8a056efc1add565671a4f8af629b6cd2cc7b
Source1:        https://raw.githubusercontent.com/jakartaee/servlet/%{version}/LICENSE.md
Source2:        jakarta.servlet-api.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
The Jakarta Servlet API defines the server-side web component interfaces used
by Java servlet containers and authentication filters.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE.md

%build
install -d target/classes
find javax -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/jakarta.servlet-api.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/jakarta.servlet-api.jar

%install
%mvn_install

%check
jar tf target/jakarta.servlet-api.jar | grep -Fx 'javax/servlet/Servlet.class'

%files -f .mfiles
%license LICENSE.md

%changelog
%autochangelog
