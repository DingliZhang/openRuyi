# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jcodings
Version:        1.0.58
Release:        %autorelease
Summary:        Byte-oriented character encodings for Java
License:        MIT
URL:            https://github.com/jruby/jcodings
VCS:            git:https://github.com/jruby/jcodings.git
#!RemoteAsset:  sha256:c81db335450421067090ebd97e5d1b69d3d5dead66797cee56f56dfa6e2156b9
Source0:        https://codeload.github.com/jruby/jcodings/tar.gz/refs/tags/jcodings-%{version}#/jcodings-jcodings-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JCodings provides character encodings, Unicode properties and transcoding
tables for Java programs that operate directly on byte arrays.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The WebDAV wagon and release attachments are for upstream publishing.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit
# The checked-in manifest still contains an older implementation version.
sed -i 's/^Implementation-Version:.*/Implementation-Version: %{version}/' MANIFEST.MF

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
