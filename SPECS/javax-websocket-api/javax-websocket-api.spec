# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javax-websocket-api
Version:        1.0
Release:        %autorelease
Summary:        Javax WebSocket client and server APIs
License:        CDDL-1.1 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/javaee/websocket-spec
VCS:            git:https://github.com/javaee/websocket-spec.git
#!RemoteAsset:  sha256:eb51f1ba72d71731072405129062b91210f7c2c6e4ab6e1f44d925102c207cc0
Source0:        https://codeload.github.com/javaee/websocket-spec/tar.gz/refs/tags/javax.websocket-all-%{version}#/%{name}-%{version}.tar.gz
Source1:        javax.websocket-api.mf
Source2:        javax.websocket-client-api.mf
Source3:        CDDL-GPL-1.1.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local

%description
The JSR 356 interfaces and annotations for the Javax WebSocket 1.0 client
and server APIs.

%package client
Summary:        Javax WebSocket client-only API

%description client
The Javax WebSocket 1.0 API classes for client applications.

%prep
%autosetup -n websocket-spec-javax.websocket-all-%{version}/api

%pom_remove_parent
%pom_xpath_set pom:project/pom:packaging 'jar' server
%pom_remove_plugin -r :spec-version-maven-plugin
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_plugin -r :maven-compiler-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :glassfish-copyright-maven-plugin
%pom_remove_plugin :maven-dependency-plugin server
%pom_remove_plugin :maven-resources-plugin server
%pom_remove_plugin :maven-jar-plugin server

# Upstream includes the compiled client classes in the combined API JAR.
cp -a client/src/main/java/javax server/src/main/java/
cp -p %{SOURCE1} server/bundle.mf
cp -p %{SOURCE2} client/bundle.mf
for module in server client; do
    %pom_add_plugin :maven-jar-plugin "$module" '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
done
cp -p %{SOURCE3} LICENSE.txt

%mvn_package :javax.websocket-client-api client

%check
jar tf server/target/javax.websocket-api-%{version}.jar \
    | grep -Fx 'javax/websocket/server/ServerContainer.class'
jar tf client/target/javax.websocket-client-api-%{version}.jar \
    | grep -Fx 'javax/websocket/WebSocketContainer.class'

%files -f .mfiles
%license LICENSE.txt

%files client -f .mfiles-client
%license LICENSE.txt

%changelog
%autochangelog
