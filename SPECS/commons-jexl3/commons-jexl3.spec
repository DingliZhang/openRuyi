# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           commons-jexl3
Version:        3.3
Release:        %autorelease
Summary:        Apache Commons JEXL expression language
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-jexl/
VCS:            git:https://gitbox.apache.org/repos/asf/commons-jexl.git
#!RemoteAsset:  sha256:80a454d5ffa9b0dbbe4068851b4ec1a8e16ba4e4be10ba56917c09c3c4f71c51
Source0:        %{maven_central_mirror}/org/apache/commons/commons-jexl3/%{version}/commons-jexl3-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-logging:commons-logging)

%description
Apache Commons JEXL implements an expression language used by Hive
metastore property management.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE
cp -p META-INF/NOTICE.txt NOTICE
cat > commons-jexl3.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.commons</groupId><artifactId>commons-jexl3</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>commons-logging</groupId><artifactId>commons-logging</artifactId><version>1.3.5</version></dependency></dependencies></project>
POM
%mvn_artifact commons-jexl3.pom target/commons-jexl3.jar

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve commons-logging:commons-logging)" -d target/classes @target/sources
jar --create --file target/commons-jexl3.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/commons-jexl3.jar | grep -Fx 'org/apache/commons/jexl3/JexlEngine.class'
jar tf target/commons-jexl3.jar | grep -Fx 'org/apache/commons/jexl3/JexlBuilder.class'

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
