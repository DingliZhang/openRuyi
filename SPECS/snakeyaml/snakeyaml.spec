# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           snakeyaml
Version:        2.5
Release:        %autorelease
Summary:        YAML parser and emitter for Java
License:        Apache-2.0
URL:            https://bitbucket.org/snakeyaml/snakeyaml
VCS:            git:https://bitbucket.org/snakeyaml/snakeyaml.git
#!RemoteAsset:  sha256:7a7d307ca9fe1663219a60045a8e5a113a69331566f9ebbe1d3b12c6781909ac
Source0:        %{maven_central_mirror}/org/yaml/snakeyaml/%{version}/snakeyaml-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
SnakeYAML is a YAML parser and emitter for Java. It is required by the
Jackson YAML dataformat module used by Flink.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > snakeyaml.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.yaml</groupId><artifactId>snakeyaml</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > sources
javac --release 21 -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/snakeyaml.jar -C target/classes .
%mvn_artifact snakeyaml.pom target/snakeyaml.jar

%install
%mvn_install

%check
jar tf target/snakeyaml.jar | grep -Fx 'org/yaml/snakeyaml/Yaml.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
