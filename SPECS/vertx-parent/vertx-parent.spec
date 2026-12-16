# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           vertx-parent
Version:        22
Release:        %autorelease
Summary:        Parent POMs and dependency management for Vert.x
License:        Apache-2.0
URL:            https://vertx.io/
VCS:            git:https://github.com/vert-x3/vertx-parent.git
#!RemoteAsset:  sha256:d1115b14165d2f04b44685bb449850de5f587771065a318958afc8c2fbfd86fd
Source0:        https://maven.aliyun.com/repository/central/io/vertx/vertx-parent/%{version}/vertx-parent-%{version}.pom
#!RemoteAsset:  sha256:30da2c37e654f06dfd5cb7365dbb976b098680d7383ed7159e63f962c6efa2ba
Source1:        https://maven.aliyun.com/repository/central/io/vertx/vertx-ext/42/vertx-ext-42.pom
#!RemoteAsset:  sha256:54fbf111ea1d1136b67fe638442dc47b3c3b79c05982d7496dc312a5e62dc907
Source2:        https://maven.aliyun.com/repository/central/io/vertx/vertx-ext-parent/42/vertx-ext-parent-42.pom
#!RemoteAsset:  sha256:cd8422b01ec5c9235ba49ae1dbd2d7ddd4a3cfbc6fa05c6a4503b60bbefcab55
Source3:        https://maven.aliyun.com/repository/central/io/vertx/vertx-dependencies/4.5.25/vertx-dependencies-4.5.25.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source4:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml.jackson:jackson-bom:pom:)
BuildRequires:  mvn(io.netty:netty-bom:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Vert.x uses these project and extension parent POMs and the module BOM
to share build settings and manage dependency versions.

%prep
%setup -q -c -T
cp -p %{SOURCE0} parent.pom
cp -p %{SOURCE2} ext-parent.pom
cp -p %{SOURCE4} LICENSE
# Source and test attachments are not part of the distribution.
%pom_remove_plugin :maven-source-plugin parent.pom
%pom_xpath_remove "pom:execution[pom:id='attach-test-jar']" parent.pom
# Extension releases contain the generated Java sources.
%pom_remove_plugin :maven-processor-plugin ext-parent.pom
%pom_remove_plugin :maven-javadoc-plugin ext-parent.pom
%pom_remove_plugin :asciidoctor-maven-plugin ext-parent.pom

%build
%mvn_artifact -Dtype=pom parent.pom
%mvn_artifact -Dtype=pom %{SOURCE1}
%mvn_artifact -Dtype=pom ext-parent.pom
%mvn_artifact -Dtype=pom %{SOURCE3}

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
