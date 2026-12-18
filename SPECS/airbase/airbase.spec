# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airbase
Version:        88
Release:        %autorelease
Summary:        Maven parents for Airlift and its Presto fork
License:        Apache-2.0
URL:            https://github.com/airlift/airbase
VCS:            git:https://github.com/airlift/airbase.git
#!RemoteAsset:  sha256:efb53fbe24e9b9fc39d3135cdebe446951f954cfa9b53feec15211d86138e353
Source0:        https://maven.aliyun.com/repository/central/io/airlift/airbase/%{version}/airbase-%{version}.pom
#!RemoteAsset:  sha256:e10527dd606a5635dbf4fe01db26c87404ef324b760c57177c10a04df5aeadce
Source1:        https://maven.aliyun.com/repository/central/com/facebook/airlift/airbase/102/airbase-102.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  maven-local

%description
These parent POMs configure Maven builds and manage dependency versions for
Airlift libraries and their counterparts maintained by the Presto project.

%prep
%setup -q -c -T
cp -p %{SOURCE0} airbase.pom
cp -p %{SOURCE1} presto-airbase.pom
cp -p %{SOURCE2} LICENSE
# Keep dependency management and the build lifecycle. SCM extensions,
# release attachments and source quality checks run only in upstream CI.
for pom in airbase.pom presto-airbase.pom; do
    %pom_xpath_remove /pom:project/pom:build/pom:extensions "$pom"
    %pom_xpath_remove "/pom:project/pom:build/pom:plugins/pom:plugin[not(pom:artifactId='maven-compiler-plugin' or pom:artifactId='maven-resources-plugin' or pom:artifactId='maven-jar-plugin' or pom:artifactId='maven-surefire-plugin')]" "$pom"
done
%mvn_file io.airlift:airbase %{name}/airbase
%mvn_file com.facebook.airlift:airbase %{name}/presto-airbase

%build
%mvn_artifact -Dtype=pom airbase.pom
%mvn_artifact -Dtype=pom presto-airbase.pom

%install
%mvn_install

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
