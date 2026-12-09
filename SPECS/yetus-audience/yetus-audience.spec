# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
Name:           yetus-audience
Version:        0.15.1
Release:        %autorelease
Summary:        Apache Yetus audience annotations
License:        Apache-2.0
URL:            https://maven.aliyun.com/repository/central/org/apache/yetus/audience-annotations/
VCS:            git:https://github.com/apache/audience-annotations.git
#!RemoteAsset:  sha256:703572c73ec0111215ed50c88f96ca9da2a5fa4ff08aababd89b48b87bbe2fcb
Source0:        https://maven.aliyun.com/repository/central/org/apache/yetus/audience-annotations/%{version}/audience-annotations-%{version}-sources.jar
Source1:        LICENSE
Source2:        audience-annotations.pom
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Annotations used by Apache projects to document API audience and stability.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
%build
install -d target/classes
find . -path './target' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/audience-annotations.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/audience-annotations.jar
%install
%mvn_install
%check
test "$(jar tf target/audience-annotations.jar | grep -c '\.class$')" -gt 0
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
