# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           fastutil
Version:        8.5.13
Release:        %autorelease
Summary:        Fast primitive-type collections for Java
License:        Apache-2.0
URL:            https://fastutil.di.unimi.it/
#!RemoteAsset:  sha256:2a2f608aae001ab65238bd1678bea89f211613b2ed10394d6753a39f359cbbb1
Source0:        %{maven_central_mirror}/it/unimi/dsi/fastutil/%{version}/fastutil-%{version}-sources.jar
Source100:      LICENSE-Apache-2.0
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
fastutil extends the Java Collections Framework by providing type-specific
maps, sets, lists and queues with a small memory footprint and fast access.

%prep
%autosetup -c -T
install -d fastutil
(cd fastutil && unzip -q %{SOURCE0})
cp -p %{SOURCE100} LICENSE-Apache-2.0

%build
install -d target/fastutil-classes
find fastutil -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/fastutil-sources
javac --release 8 -encoding UTF-8 -d target/fastutil-classes @target/fastutil-sources
jar --create --file target/fastutil.jar -C target/fastutil-classes .

%install
cat > fastutil.pom <<'EOF_POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>it.unimi.dsi</groupId>
  <artifactId>fastutil</artifactId>
  <version>8.5.13</version>
  <packaging>jar</packaging>
</project>
EOF_POM
%mvn_artifact fastutil.pom target/fastutil.jar
%mvn_install

%check
jar tf target/fastutil.jar | grep -Fx 'it/unimi/dsi/fastutil/ints/Int2ObjectOpenHashMap.class'
jar tf target/fastutil.jar | grep -Fx 'it/unimi/dsi/fastutil/longs/LongOpenHashSet.class'

%files -f .mfiles
%license LICENSE-Apache-2.0

%changelog
%autochangelog
