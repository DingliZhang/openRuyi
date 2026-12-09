# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
Name:           commons-cli
Version:        1.6.0
Release:        %autorelease
Summary:        Apache Commons CLI
License:        Apache-2.0
URL:            https://maven.aliyun.com/repository/central/commons-cli/commons-cli/
VCS:            git:https://github.com/apache/commons-cli.git
#!RemoteAsset:  sha256:74bd521ea87a2981f9869e3c576a74e9da9a403845fc587354cc62f48f1533a1
Source0:        https://maven.aliyun.com/repository/central/commons-cli/commons-cli/%{version}/commons-cli-%{version}-sources.jar
Source1:        LICENSE
Source2:        commons-cli.pom
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Apache Commons CLI provides an API for parsing command-line options.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
%build
install -d target/classes
find . -path './target' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/commons-cli.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/commons-cli.jar
%install
%mvn_install
%check
test "$(jar tf target/commons-cli.jar | grep -c '\.class$')" -gt 0
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
