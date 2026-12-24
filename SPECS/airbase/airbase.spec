# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airbase
Version:        435
Release:        %autorelease
Summary:        Maven parents for Airlift and its Presto fork
License:        Apache-2.0
URL:            https://github.com/airlift/airbase
VCS:            git:https://github.com/airlift/airbase.git
#!RemoteAsset:  sha256:58de35a51cc0ea5bc4e83e227b82c6db353f23411b0b0da21ece7d9a97fedaa6
Source0:        https://maven.aliyun.com/repository/central/io/airlift/airbase/%{version}/airbase-%{version}.pom
#!RemoteAsset:  sha256:6971d2bd0b2129004bcec8c9f8516313c90c41b40ca98f0a70ac9405b7e85018
Source1:        https://maven.aliyun.com/repository/central/com/facebook/airlift/airbase/109/airbase-109.pom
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
# Let Surefire select its own provider when tests are enabled.
%pom_xpath_remove "pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:dependencies" airbase.pom
# Keep the upstream quality profiles out of offline consumer builds.
%pom_xpath_remove "/pom:project/pom:profiles/pom:profile[pom:activation/pom:property/pom:name='air.check.skip-all']" airbase.pom
# Consumers use the managed Airlift versions. Unrelated platform imports
# would require the entire upstream CI stack for this parent alone.
%pom_xpath_remove "/pom:project/pom:dependencyManagement/pom:dependencies/pom:dependency[pom:scope='import']" airbase.pom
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
