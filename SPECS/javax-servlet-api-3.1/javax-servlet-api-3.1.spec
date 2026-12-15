# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javax-servlet-api-3.1
Version:        3.1.0
Release:        %autorelease
Summary:        Java Servlet 3.1 API
License:        CDDL-1.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://jakarta.ee/
VCS:            git:https://github.com/javaee/servlet-spec.git
#!RemoteAsset:  sha256:00538e954d89c91acabecce7c9e483e28ffa9a8680e75a8d2e8681fb9175a413
Source0:        https://codeload.github.com/javaee/servlet-spec/tar.gz/refs/tags/%{version}#/servlet-spec-%{version}.tar.gz
Source1:        servlet31.mf
Source2:        LICENSE.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local

%description
The Servlet 3.1 API for containers such as Jetty 9 that implement the
interfaces defined before Servlet 4 added new abstract methods.

%prep
%autosetup -n servlet-spec-%{version}
pushd src/main/java
    install -d ../resources
    find javax -type f ! -name '*.java' -exec cp --parents -p '{}' ../resources/ \;
    install -Dpm 0644 %{SOURCE2} ../resources/META-INF/LICENSE.txt
popd

cp -p %{SOURCE1} servlet-api.mf
%pom_remove_parent
%pom_xpath_remove pom:project/pom:build
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive><manifestFile>servlet-api.mf</manifestFile></archive>
  </configuration>'

%mvn_compat_version :javax.servlet-api %{version}

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE.txt

%changelog
%autochangelog
