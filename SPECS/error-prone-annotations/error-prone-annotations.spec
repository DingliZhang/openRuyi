# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Gson is needed by Maven Resolver before maven-local is available.
%bcond bootstrap 1

Name:           error-prone-annotations
Version:        2.54.0
Release:        %autorelease
Summary:        Annotations for Error Prone static analysis
License:        Apache-2.0
URL:            https://errorprone.info/
VCS:            git:https://github.com/google/error-prone.git
#!RemoteAsset:  sha256:0cb4ca664786f1fee59be20930849a4b92ac41c7e1f17508fb71f275dad0a422
Source0:        https://codeload.github.com/google/error-prone/tar.gz/refs/tags/v%{version}#/error-prone-%{version}.tar.gz
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:bnd-maven-plugin)
%endif

%description
Annotations that help Error Prone identify and report misuse of Java APIs.

%prep
%autosetup -n error-prone-%{version}
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin -r :central-publishing-maven-plugin
%pom_remove_plugin :maven-toolchains-plugin
# Surefire uses the build JDK directly on the distribution toolchain.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration/pom:jdkToolchain"
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-site-plugin
# Maven reads extensions before applying -pl. Only core uses this one to
# select protoc, which the annotations reactor does not run.
%pom_xpath_remove "pom:build/pom:extensions/pom:extension[pom:artifactId='os-maven-plugin']" core

%if %{with bootstrap}
%pom_remove_plugin -r :bnd-maven-plugin
%pom_xpath_remove -rf pom:manifestFile
%endif

%build
%mvn_build -j -f -- -pl :error_prone_annotations -am

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
