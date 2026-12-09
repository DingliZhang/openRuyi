# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsoup
Version:        1.19.1
Release:        %autorelease
Summary:        Java HTML parser
License:        MIT
URL:            https://jsoup.org/
VCS:            git:https://github.com/jhy/jsoup.git
#!RemoteAsset:  sha256:54838f69298a69e4b1f5f45b659f5206978b41bcc2a4e13438220f1a1d601ab1
Source0:        https://maven.aliyun.com/repository/central/org/jsoup/%{name}/%{version}/%{name}-%{version}-sources.jar
Source1:        jsoup.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  unzip

%description
jsoup is a Java library for working with HTML. This package is needed by the
Maven plugin tools used to build Maven plugins.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/jsoup/LICENSE LICENSE

%build
install -d target/classes target
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -cp "$(xmvn-resolve org.jspecify:jspecify)" -d target/classes @target/sources
cp -a META-INF target/classes/
jar --create --file target/%{name}.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/%{name}.jar

%install
%mvn_install

%check
jar tf target/%{name}.jar | grep -Fx 'org/jsoup/Jsoup.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
