# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           errorprone-annotations
Version:        2.48.0
Release:        %autorelease
Summary:        Error Prone compile-time annotations
License:        Apache-2.0
URL:            https://errorprone.info/
VCS:            git:https://github.com/google/error-prone.git
#!RemoteAsset:  sha256:5c1c7b797aa1effa050a06d2d98534a28750f5fa8bcca56d8f49a866ca8bd03f
Source0:        %{maven_central_mirror}/com/google/errorprone/error_prone_annotations/%{version}/error_prone_annotations-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Compile-time annotations used by Error Prone and by several Java libraries.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > error_prone_annotations.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.google.errorprone</groupId><artifactId>error_prone_annotations</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
jar --create --file target/error_prone_annotations.jar -C target/classes .
%mvn_artifact error_prone_annotations.pom target/error_prone_annotations.jar
%install
%mvn_install
%check
jar tf target/error_prone_annotations.jar | grep -Fx 'com/google/errorprone/annotations/RestrictedApi.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
