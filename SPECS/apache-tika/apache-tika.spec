# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-tika
Version:        4.3.0
Release:        %autorelease
Summary:        Apache Tika media type detection and parser API
License:        Apache-2.0
URL:            https://github.com/apache/tika
VCS:            git:https://github.com/apache/tika.git
#!RemoteAsset:  sha256:ad73613e7ced6ae7ae4811f49f03d6320f65d3b6dec067129b1d56d97971ab77
Source0:        https://codeload.github.com/apache/tika/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=21

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-secure-xml)
BuildRequires:  mvn(org.commonmark:commonmark)
BuildRequires:  mvn(org.commonmark:commonmark-ext-gfm-strikethrough)
BuildRequires:  mvn(org.commonmark:commonmark-ext-gfm-tables)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)

%description
Apache Tika Core detects media types from document contents. This
package includes the parser interfaces and component annotation
processor used by Tika extensions.

%prep
%autosetup -n tika-%{version}
# The upstream parent configures every parser distribution and its
# publication extensions. Build the core and its processor together.
rm .mvn/extensions.xml .mvn/maven.config
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.tika</groupId>
  <artifactId>tika-core-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>tika-annotation-processor</module>
    <module>tika-core</module>
  </modules>
</project>
EOF
%mvn_package :tika-core-reactor __noinstall
%pom_xpath_remove pom:parent tika-annotation-processor tika-core
%pom_xpath_inject pom:project '<groupId>org.apache.tika</groupId><version>%{version}</version>' tika-annotation-processor tika-core
%pom_xpath_set pom:packaging jar tika-core
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" tika-core
%pom_xpath_inject 'pom:dependencies/pom:dependency[not(pom:version)]' '<version>any</version>' tika-core
%pom_change_dep org.slf4j:slf4j-api ::2 tika-core
%pom_change_dep org.osgi:org.osgi.compendium org.osgi:org.osgi.util.tracker:any:provided tika-core
%pom_xpath_remove "pom:build/pom:plugins/pom:plugin[pom:artifactId!='maven-compiler-plugin']" tika-annotation-processor tika-core

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
