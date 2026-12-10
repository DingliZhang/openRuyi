# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           commons-pool2
Version:        2.11.1
Release:        %autorelease
Summary:        Apache Commons object pooling library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-pool/
VCS:            git:https://gitbox.apache.org/repos/asf/commons-pool.git
#!RemoteAsset:  sha256:00f8a2910e6c36784384f382fb6edc61a0e856c550ee866e8d285cdd3c167111
Source0:        %{maven_central_mirror}/org/apache/commons/commons-pool2/%{version}/commons-pool2-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Apache Commons Pool provides object pooling primitives. Optional CGLIB
proxy integration is omitted from this bootstrap build.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE
cp -p META-INF/NOTICE.txt NOTICE
rm -f org/apache/commons/pool2/proxy/CglibProxyHandler.java org/apache/commons/pool2/proxy/CglibProxySource.java
cat > commons-pool2.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.apache.commons</groupId><artifactId>commons-pool2</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact commons-pool2.pom target/commons-pool2.jar

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/commons-pool2.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/commons-pool2.jar | grep -Fx 'org/apache/commons/pool2/ObjectPool.class'
jar tf target/commons-pool2.jar | grep -Fx 'org/apache/commons/pool2/impl/GenericObjectPool.class'

%files -f .mfiles
%license LICENSE
%doc NOTICE

%changelog
%autochangelog
