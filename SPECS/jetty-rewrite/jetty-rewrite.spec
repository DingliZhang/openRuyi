# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
%global jetty_version 9.4.58.v20250814

Name:           jetty-rewrite
Version:        9.4.58
Release:        %autorelease
Summary:        Jetty rewrite handler module
License:        Apache-2.0 OR EPL-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:3088719201df7fcd2bebff75791e4f5eaf378f8427bc98bdc8c78a0a28787424
Source0:        %{maven_central_mirror}/org/eclipse/jetty/jetty-rewrite/%{jetty_version}/jetty-rewrite-%{jetty_version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(javax.servlet:javax.servlet-api) = 4.0.1
BuildRequires:  mvn(org.eclipse.jetty:jetty-http) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-io) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-server) = %{jetty_version}
BuildRequires:  mvn(org.eclipse.jetty:jetty-util) = %{jetty_version}

%description
The Jetty rewrite module provides rewrite and redirect rules for the Jetty
server. It is built as a separate Maven artifact because the inherited Jetty
package does not expose this module through XMvn.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cp -p META-INF/NOTICE.txt NOTICE.txt
cat > jetty-rewrite.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.eclipse.jetty</groupId>
  <artifactId>jetty-rewrite</artifactId>
  <version>9.4.58.v20250814</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency><groupId>javax.servlet</groupId><artifactId>javax.servlet-api</artifactId><version>4.0.1</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-http</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-io</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-server</artifactId><version>9.4.58.v20250814</version></dependency>
    <dependency><groupId>org.eclipse.jetty</groupId><artifactId>jetty-util</artifactId><version>9.4.58.v20250814</version></dependency>
  </dependencies>
</project>
POM

%build
cp="$(echo \
    $(xmvn-resolve javax.servlet:javax.servlet-api:4.0.1) \
    $(xmvn-resolve org.eclipse.jetty:jetty-http:%{jetty_version}) \
    $(xmvn-resolve org.eclipse.jetty:jetty-io:%{jetty_version}) \
    $(xmvn-resolve org.eclipse.jetty:jetty-server:%{jetty_version}) \
    $(xmvn-resolve org.eclipse.jetty:jetty-util:%{jetty_version}) | tr ' ' ':')"
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$cp" -d target/classes @target/sources
jar --create --file target/jetty-rewrite.jar -C target/classes .
%mvn_artifact jetty-rewrite.pom target/jetty-rewrite.jar

%install
%mvn_install

%check
jar tf target/jetty-rewrite.jar | grep -Fx 'org/eclipse/jetty/rewrite/handler/RewriteHandler.class'
jar tf target/jetty-rewrite.jar | grep -Fx 'org/eclipse/jetty/rewrite/handler/RedirectRegexRule.class'

%files -f .mfiles
%license LICENSE NOTICE.txt

%changelog
%autochangelog
