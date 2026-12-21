# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           joni
Version:        2.2.12
Release:        %autorelease
Summary:        Java implementation of the Oniguruma regular expression engine
License:        MIT
URL:            https://github.com/jruby/joni
VCS:            git:https://github.com/jruby/joni.git
#!RemoteAsset:  sha256:5c2f2c5c64b98d0cc87e7211c7b6e57f97ae3e91129c1c021d9dfbfdaee0c1ea
Source0:        https://codeload.github.com/jruby/joni/tar.gz/refs/tags/joni-%{version}#/joni-joni-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jruby.jcodings:jcodings)

%description
Joni matches regular expressions against byte arrays using the character
encodings supplied by JCodings. It supports multiple regular expression
syntaxes and Unicode character properties.

%prep
%autosetup -n %{name}-%{name}-%{version}
# The WebDAV wagon and release attachments are for upstream publishing.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_dep junit:junit
# The checked-in manifest still contains an older implementation version.
sed -i 's/^Implementation-Version:.*/Implementation-Version: %{version}/' MANIFEST.MF

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
