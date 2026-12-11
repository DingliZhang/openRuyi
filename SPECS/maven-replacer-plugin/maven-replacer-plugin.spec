# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-replacer-plugin
Version:        1.5.3
Release:        %autorelease
Summary:        Maven plugin for replacing text and XML content
License:        Apache-2.0
URL:            https://code.google.com/archive/p/maven-replacer-plugin/
#!RemoteAsset:  sha256:aa16e5f2f2f50f05b8d65ae88853984316d9a293d0151abe5c00b57a8cba1cad
Source0:        https://storage.googleapis.com/google-code-archive-source/v2/code.google.com/maven-replacer-plugin/source-archive.zip#/maven-replacer-source-archive.zip
BuildArch:      noarch
BuildSystem:    maven
# The original tests use the retired Mockito all-in-one artifact.
BuildOption(build):  -j -f

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(commons-lang:commons-lang)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(xerces:xercesImpl)

%description
The Maven Replacer plugin applies regular expression or literal text
substitutions and XML transformations during a Maven build.

%prep
%autosetup -c -T
# The complete tagged SVN tree is part of the Google Code source archive.
unzip -q %{SOURCE0} 'maven-replacer-plugin/tags/replacer-%{version}/trunk/*' -x '*/.svn/*'
cp -a maven-replacer-plugin/tags/replacer-%{version}/trunk/. .
%pom_remove_parent
%pom_remove_plugin :dashboard-maven-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_plugin :maven-release-plugin
sed -i 's|<source>1.5</source>|<source>8</source>|; s|<target>1.5</target>|<target>8</target>|' pom.xml

%check
unzip -p target/replacer-%{version}.jar META-INF/maven/plugin.xml > plugin.xml
grep -F '<goal>replace</goal>' plugin.xml

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
