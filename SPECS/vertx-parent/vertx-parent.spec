# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-parent
Version:        23
Release:        %autorelease
Summary:        Parent POMs and dependency management for Vert.x
License:        Apache-2.0
URL:            https://vertx.io/
VCS:            git:https://github.com/vert-x3/vertx-parent.git
#!RemoteAsset:  sha256:e2a9133f984911ef10ca46e626942b2dff2c7a81671db57cbec0fa48ffebcd90
Source0:        https://maven.aliyun.com/repository/central/io/vertx/vertx-parent/%{version}/vertx-parent-%{version}.pom
#!RemoteAsset:  sha256:01942a9b8f0df1c8a41c3053a22e2aab23995bdc297143abfef4598d7339bc61
Source1:        https://maven.aliyun.com/repository/central/io/vertx/vertx5-parent/15/vertx5-parent-15.pom
#!RemoteAsset:  sha256:a0693717c888d738e99c3c1aa6d1b1cc80297559ce988be50e3c79fbc63f30a3
Source2:        https://maven.aliyun.com/repository/central/io/vertx/vertx-dependencies/5.2.5/vertx-dependencies-5.2.5.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source3:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(tools.jackson:jackson-bom:pom:)

%description
Vert.x uses the shared parent POMs and a module BOM to configure Maven
builds and manage dependency versions across the Vert.x libraries.

%prep
%setup -q -c -T
cp -p %{SOURCE0} parent.pom
cp -p %{SOURCE1} vertx5-parent.pom
cp -p %{SOURCE3} LICENSE
# Do not publish source and test artifacts from the shared parent POMs.
%pom_remove_plugin :maven-source-plugin parent.pom vertx5-parent.pom
%pom_xpath_remove "pom:execution[pom:id='attach-test-jar']" parent.pom vertx5-parent.pom

%build
%mvn_artifact -Dtype=pom parent.pom
%mvn_artifact -Dtype=pom vertx5-parent.pom
%mvn_artifact -Dtype=pom %{SOURCE2}

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
