# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jetbrains-annotations
Version:        26.0.2
Release:        %autorelease
Summary:        JetBrains Java annotations
License:        Apache-2.0
URL:            https://github.com/JetBrains/java-annotations
VCS:            git:https://github.com/JetBrains/java-annotations.git
#!RemoteAsset:  sha256:a3bea3ada0af186437f8f3a089e6b0f52ac5aa068c1cb829058fb8a5069f6b0f
Source0:        %{maven_central_mirror}/org/jetbrains/annotations/%{version}/annotations-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
JetBrains annotations document nullability, concurrency, and API contracts.
They are compile-time metadata used by several Java libraries.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > annotations.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.jetbrains</groupId><artifactId>annotations</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
jar --create --file target/annotations.jar -C target/classes .
%mvn_artifact annotations.pom target/annotations.jar
%install
%mvn_install
%check
jar tf target/annotations.jar | grep -Fx 'org/jetbrains/annotations/Nullable.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
