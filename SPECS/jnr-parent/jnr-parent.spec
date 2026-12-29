# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-parent
Version:        0.0.4
Release:        %autorelease
Summary:        Shared Maven parent for Java Native Runtime libraries
License:        MIT
URL:            https://github.com/jnr/parent
VCS:            git:https://github.com/jnr/parent.git
#!RemoteAsset:  sha256:b0a9190fbd3c38a20b0dbe2f98a14cb17bdb4ef0a8959807ecdfad2ce77b5a67
Source0:        https://codeload.github.com/jnr/parent/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

%description
The JNR parent supplies compiler and bundle settings shared by the Java
Native Runtime projects, including JFFI and the platform constants.

%prep
%autosetup -n parent-%{name}-%{version}
# Parent consumers never publish artifacts to Maven Central.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-release-plugin
# Surefire can use the JDK running Maven without a user toolchains.xml.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:jdkToolchain"

%build
%mvn_artifact -Dtype=pom pom.xml

%install
%mvn_install

%files -f .mfiles
%doc README.md

%changelog
%autochangelog
