# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit 7a992498985faab755e26269d4bfec2643a8c220

Name:           junit-addons
Version:        1.6~20160919git7a99249
Release:        %autorelease
Summary:        Additional assertions and utilities for JUnit
License:        LicenseRef-JUnit-addons
URL:            https://junit-addons.sourceforge.net/
VCS:            git:https://github.com/glmars/junit-addons.git
#!RemoteAsset:  sha256:6945788d9b984b93fb963a9873d81bb2642f88e668edb9a90a7dd6694a076bb8
Source0:        https://codeload.github.com/glmars/junit-addons/tar.gz/%{commit}#/junit-addons-%{commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.jdom:jdom)

%description
JUnit-addons provides assertions for collections, files, XML and other
data types, together with test suite and reflection utilities.

%prep
%autosetup -n junit-addons-%{commit}

# The sources predate the enum keyword introduced in Java 5.
sed -i 's/\<enum\>/entries/g' src/main/java/junitx/util/NamingUtil.java
%pom_xpath_set pom:project/pom:version %{version}
%pom_xpath_set pom:properties/pom:java.version 8
%pom_change_dep ant:ant org.apache.ant:ant
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

%files -f .mfiles
%doc README WHATSNEW
%license LICENSE

%changelog
%autochangelog
