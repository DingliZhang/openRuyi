# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dirgra
Version:        0.3
Release:        %autorelease
Summary:        Directed graphs for Java
License:        EPL-1.0
URL:            https://github.com/jruby/dirgra
VCS:            git:https://github.com/jruby/dirgra.git
#!RemoteAsset:  sha256:4f4f6d1ced38a843c58982a66725e055468801847e630c13d0fe8d7f755f7536
Source0:        https://codeload.github.com/jruby/dirgra/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Dirgra provides directed graphs with vertex and edge data, traversal
and filtering operations for Java applications.

%prep
%autosetup
# WebDAV is only used for publishing releases.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit
sed -i 's/^Implementation-Version:.*/Implementation-Version: %{version}/' MANIFEST.MF

# Use the oldest Java source level supported by the default JDK.
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:source" 1.8
%pom_xpath_set "pom:plugin[pom:artifactId='maven-compiler-plugin']/pom:configuration/pom:target" 1.8

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
