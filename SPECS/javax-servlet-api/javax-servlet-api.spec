# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
Name: javax-servlet-api
Version: 4.0.1
Release: %autorelease
Summary: Java Servlet API
License: CDDL-1.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL: https://jakarta.ee/
#!RemoteAsset:  sha256:a2826761ae88535afb0a3a049eacc846494e22627a1dcf14de37b956ca8748d6
Source0: https://maven.aliyun.com/repository/central/javax/servlet/javax.servlet-api/%{version}/javax.servlet-api-%{version}-sources.jar
Source2: javax.servlet-api.pom
BuildArch: noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Java Servlet 4 API.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE
%build
install -d target/classes
find javax -type f -name '*.java' ! -name module-info.java|sort > target/sources
javac --release 11 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/javax.servlet-api.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/javax.servlet-api.jar
%install
%mvn_install
%check
jar tf target/javax.servlet-api.jar|grep -Fx javax/servlet/Servlet.class
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
