# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jvnet-parent
Version:        5
Release:        %autorelease
Summary:        Java.net project parent POMs
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/net.java/jvnet-parent
# VCS: No VCS link available
#!RemoteAsset:  sha256:1af699f8d9ddab67f9a0d202fbd7915eb0362a5a6dfd5ffc54cafa3465c9cb0a
Source0:        https://maven.aliyun.com/repository/central/net/java/jvnet-parent/%{version}/jvnet-parent-%{version}.pom
#!RemoteAsset:  sha256:281440811268e65d9e266b3cc898297e214e04f09740d0386ceeb4a8923d63bf
Source1:        https://maven.aliyun.com/repository/central/net/java/jvnet-parent/1/jvnet-parent-1.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local

%description
These POMs provide common build settings inherited by JavaMail and
the GlassFish specification version plugin.

%prep
%autosetup -c -T
install -Dpm 0644 %{SOURCE1} 1/pom.xml
install -pm 0644 %{SOURCE2} LICENSE
# The original parent excludes obsolete versions of the Maven release tool.
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-enforcer-plugin']" 1

%build
%mvn_compat_version net.java:jvnet-parent:pom:%{version} "" %{version}
%mvn_compat_version net.java:jvnet-parent:pom:1 1
%mvn_artifact -Dtype=pom %{SOURCE0}
%mvn_artifact -Dtype=pom 1/pom.xml

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
