# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-el-api
Version:        3.0.2
Release:        %autorelease
Summary:        Jakarta Expression Language API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/expression-language
#!RemoteAsset:  sha256:e3bca993cd71215c1df298fc2e5a71610e342b7089bfdccb0dd0ce02a495edd3
Source0:        https://maven.aliyun.com/repository/central/jakarta/el/jakarta.el-api/%{version}/jakarta.el-api-%{version}-sources.jar
#!RemoteAsset:  sha256:6e1f002892b81cbe0647019b150c8a056efc1add565671a4f8af629b6cd2cc7b
Source1:        https://raw.githubusercontent.com/jakartaee/pages/master/LICENSE.md
Source2:        jakarta.el-api.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Jakarta Expression Language API built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/jakarta.el-api.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/jakarta.el-api.jar

%install
%mvn_install

%check
jar tf target/jakarta.el-api.jar | grep -Fx 'javax/el/ELResolver.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
