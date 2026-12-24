# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           remotetea
Version:        1.1.6
Release:        %autorelease
Summary:        ONC RPC client and server library for Java
License:        LGPL-2.0-or-later
URL:            https://sourceforge.net/projects/remotetea/
VCS:            git:https://git.code.sf.net/p/remotetea/code
#!RemoteAsset:  sha256:8ca5ab05ef5d2951633fdde25f607065143fbf396bfb3f7f4d4ced8fe2762167
Source0:        https://downloads.sourceforge.net/project/remotetea/remotetea/%{version}/remotetea-src-%{version}.zip
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  unzip

%description
Remote Tea implements the ONC RPC protocol and XDR encoders and decoders.
Java clients use it to exchange messages with RPC servers, including
Ganglia metric collection services.

%prep
%autosetup -n %{name}
# The runtime library does not need the server daemon, generator or Maven plugin.
%pom_disable_module information
%pom_disable_module jrpcgen
%pom_disable_module jportmap
%pom_disable_module maven-plugin
# Install the same documentation and license directly from this source tree.
%pom_remove_plugin :maven-remote-resources-plugin oncrpc

%files -f .mfiles
%doc information/src/main/resources/META-INF/readme.html
%license information/src/main/resources/META-INF/LICENSE.txt

%changelog
%autochangelog
