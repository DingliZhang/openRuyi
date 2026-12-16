# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           npn-api
Version:        1.1.1.v20141010
Release:        %autorelease
Summary:        Jetty TLS Next Protocol Negotiation API
License:        EPL-1.0 OR Apache-2.0
URL:            https://eclipse.googlesource.com/jetty/org.eclipse.jetty.npn/
VCS:            git:https://eclipse.googlesource.com/jetty/org.eclipse.jetty.npn
# Gitiles creates archives with varying timestamps. Its text endpoint
# serves the stable base64 encoding of the Java source and project POM.
#!RemoteAsset:  sha256:8cc3c8fb4d01c4a8999c2aa221234066a0f2d2157ca49c287b13cda48391b6a3
Source0:        https://eclipse.googlesource.com/jetty/org.eclipse.jetty.npn/+/refs/tags/npn-api-%{version}/src/main/java/org/eclipse/jetty/npn/NextProtoNego.java?format=TEXT#/NextProtoNego.java.b64
#!RemoteAsset:  sha256:04b6d1a74141933e4469165fb8ad3ab23951a29b8884621381b2c99784844ce9
Source1:        https://eclipse.googlesource.com/jetty/org.eclipse.jetty.npn/+/refs/tags/npn-api-%{version}/pom.xml?format=TEXT#/npn-api.pom.b64
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Jetty's Next Protocol Negotiation API lets Java TLS implementations
register client and server callbacks for selecting an application
protocol. This package supplies the Java interfaces used by Netty 3.

%prep
%autosetup -c -T
src=src/main/java/org/eclipse/jetty/npn
mkdir -p "$src"
base64 -d %{SOURCE0} > "$src/NextProtoNego.java"
base64 -d %{SOURCE1} > pom.xml
sed -n '/^package /q; p' "$src/NextProtoNego.java" > LICENSE

%pom_remove_parent
# Keep the parent build's three-component OSGi package version.
%pom_add_plugin org.codehaus.mojo:build-helper-maven-plugin . '
  <executions>
    <execution>
      <goals><goal>parse-version</goal></goals>
    </execution>
  </executions>'
%pom_remove_plugin :maven-enforcer-plugin
%pom_xpath_set pom:configuration/pom:source 8
%pom_xpath_set pom:configuration/pom:target 8

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
