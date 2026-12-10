# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           caffeine
Version:        3.3.1
Release:        %autorelease
Summary:        High-performance Java caching library
License:        Apache-2.0
URL:            https://github.com/ben-manes/caffeine
VCS:            git:https://github.com/ben-manes/caffeine.git
#!RemoteAsset:  sha256:b1c9e864d31e0faf8fdc9a7b846a4c931969fd7dec64d141286e5ee84ff514b1
Source0:        %{maven_central_mirror}/com/github/ben-manes/caffeine/caffeine/%{version}/caffeine-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://raw.githubusercontent.com/ben-manes/caffeine/v%{version}/LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations) = 2.36.0
BuildRequires:  mvn(org.jspecify:jspecify) = 1.0.0
%description
Caffeine is a high-performance Java caching library used by HBase. The
package is built from the upstream source artifact.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > caffeine.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.github.ben-manes.caffeine</groupId><artifactId>caffeine</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > sources
errorprone=$(xmvn-resolve com.google.errorprone:error_prone_annotations:2.36.0)
jspecify=$(xmvn-resolve org.jspecify:jspecify:1.0.0)
javac --release 11 -encoding UTF-8 -cp "$errorprone:$jspecify" -d target/classes @sources
(cd com/github/benmanes/caffeine 2>/dev/null && find . -type f ! -name '*.java' -print0 | tar --null -cf - -T - | tar -xf - -C ../../../target/classes) || true
jar --create --file target/caffeine.jar -C target/classes .
%mvn_artifact caffeine.pom target/caffeine.jar
%install
%mvn_install
%check
jar tf target/caffeine.jar | grep -Fx 'com/github/benmanes/caffeine/cache/Caffeine.class'
jar tf target/caffeine.jar | grep -Fx 'com/github/benmanes/caffeine/cache/LoadingCache.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
