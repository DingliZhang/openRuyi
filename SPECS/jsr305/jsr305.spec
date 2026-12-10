# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jsr305
Version:        3.0.2
Release:        %autorelease
Summary:        JSR-305 annotations for static analysis
License:        Apache-2.0
URL:            https://github.com/findbugsproject/findbugs
#!RemoteAsset:  sha256:1c9e85e272d0708c6a591dc74828c71603053b48cc75ae83cce56912a2aa063b
Source0:        %{maven_central_mirror}/com/google/code/findbugs/jsr305/%{version}/jsr305-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
JSR-305 annotations used by Java static-analysis tools and by several Apache
big-data source trees.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE-2.0.txt

%build
install -d target/classes
find javax -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/jsr305.jar -C target/classes .
cat > jsr305.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.google.code.findbugs</groupId><artifactId>jsr305</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact jsr305.pom target/jsr305.jar

%install
%mvn_install

%check
jar tf target/jsr305.jar | grep -Fx 'javax/annotation/Nonnull.class'
jar tf target/jsr305.jar | grep -Fx 'javax/annotation/meta/TypeQualifier.class'

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
