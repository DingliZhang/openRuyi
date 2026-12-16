# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit  4681af82a4790f77cfc0b9e8ed3877bff272ea9f

Name:           google-api-services
Version:        1.20250420
Release:        %autorelease
Summary:        Google Cloud Storage and IAM Credentials REST clients for Java
License:        Apache-2.0
URL:            https://github.com/googleapis/google-api-java-client-services
VCS:            git:https://github.com/googleapis/google-api-java-client-services.git
#!RemoteAsset:  sha256:c26c7f33c0b8362acaf42e7b3fa710302720ac1deddabb3a98b9808d98915c6d
Source0:        https://codeload.github.com/googleapis/google-api-java-client-services/tar.gz/%{commit}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.api-client:google-api-client)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)

%description
The generated Storage and IAM Credentials v1 clients provide access to
the JSON service APIs used by Google Cloud Storage and Hadoop.

%prep
%autosetup -c -T
archive=google-api-java-client-services-%{commit}
tar -xf %{SOURCE0} --strip-components=1 "$archive"/{LICENSE,README.md} \
    "$archive"/clients/google-api-services-{storage,iamcredentials}/v1/2.0.0
# The services in this source snapshot have separate upstream revisions.
cat > pom.xml <<'EOF'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.google.apis</groupId>
  <artifactId>google-api-services-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>clients/google-api-services-storage/v1/2.0.0</module>
    <module>clients/google-api-services-iamcredentials/v1/2.0.0</module>
  </modules>
</project>
EOF
%mvn_package :google-api-services-reactor __noinstall
%pom_xpath_remove pom:build/pom:plugins clients/google-api-services-{storage,iamcredentials}/v1/2.0.0

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
