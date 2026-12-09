# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-servlet-jsp-api
Version:        2.3.6
Release:        %autorelease
Summary:        Jakarta Servlet JSP API
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/jakartaee/pages
#!RemoteAsset:  sha256:d7603f77eb47b7ef678a26964305a59c7b09d5a4d7168f141ee41499357d23ac
Source0:        https://maven.aliyun.com/repository/central/jakarta/servlet/jsp/jakarta.servlet.jsp-api/%{version}/jakarta.servlet.jsp-api-%{version}-sources.jar
#!RemoteAsset:  sha256:6e1f002892b81cbe0647019b150c8a056efc1add565671a4f8af629b6cd2cc7b
Source1:        https://raw.githubusercontent.com/jakartaee/pages/master/LICENSE.md
Source2:        jakarta.servlet.jsp-api.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 4.0.4
BuildRequires:  mvn(jakarta.el:jakarta.el-api)

%description
Jakarta Servlet JSP API built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve jakarta.servlet:jakarta.servlet-api):$(xmvn-resolve jakarta.el:jakarta.el-api)" -d target/classes @target/sources
jar --create --file target/jakarta.servlet.jsp-api.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/jakarta.servlet.jsp-api.jar

%install
%mvn_install

%check
jar tf target/jakarta.servlet.jsp-api.jar | grep -Fx 'javax/servlet/jsp/JspFactory.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
