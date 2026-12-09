# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           snakeyaml-engine
Version:        2.6
Release:        %autorelease
Summary:        SnakeYAML Engine YAML parser and emitter
License:        Apache-2.0
URL:            https://bitbucket.org/snakeyaml/snakeyaml-engine
VCS:            hg:https://bitbucket.org/snakeyaml/snakeyaml-engine
#!RemoteAsset:  sha256:da277b3176dca953b66bc4377de8c1ce44da2a96b39dfa07dcd31aa1eb437644
Source0:        %{maven_central_mirror}/org/snakeyaml/snakeyaml-engine/%{version}/snakeyaml-engine-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
SnakeYAML Engine is a YAML parser and emitter used by Apache Flink.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > snakeyaml-engine.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.snakeyaml</groupId><artifactId>snakeyaml-engine</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/snakeyaml-engine.jar -C target/classes .
%mvn_artifact snakeyaml-engine.pom target/snakeyaml-engine.jar
%install
%mvn_install
%check
jar tf target/snakeyaml-engine.jar | grep -Fx 'org/snakeyaml/engine/v2/api/Load.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
