# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dirgra
Version:        0.6
Release:        %autorelease
Summary:        Directed graphs for Java
License:        EPL-1.0
URL:            https://github.com/jruby/dirgra
VCS:            git:https://github.com/jruby/dirgra.git
#!RemoteAsset:  sha256:d20243f9c37d97c51e1203c01b4dd76c65aa22f3b7c290f28c0f8e07989afb40
Source0:        https://codeload.github.com/jruby/dirgra/tar.gz/refs/tags/dirgra-%{version}#/%{name}-%{version}.tar.gz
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
%autosetup -n dirgra-dirgra-%{version}
# WebDAV is only used for publishing releases.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
sed -i 's/^Implementation-Version:.*/Implementation-Version: %{version}/' MANIFEST.MF

# Use the oldest Java source level supported by the default JDK.

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
