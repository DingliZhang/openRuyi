# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           objenesis
Version:        3.4
Release:        %autorelease
Summary:        Object instantiation without constructors
License:        Apache-2.0
URL:            https://objenesis.org/
VCS:            git:https://github.com/easymock/objenesis.git
#!RemoteAsset:  sha256:896fa899a262c2f0f7e661848025fad22349300a5247ac175510993a9a5eede9
Source0:        %{maven_central_mirror}/org/objenesis/objenesis/%{version}/objenesis-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Objenesis creates object instances without invoking constructors. It is used
by Kryo and several serialization frameworks.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > objenesis.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.objenesis</groupId><artifactId>objenesis</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac -source 8 -target 8 -XDignore.symbol.file -encoding UTF-8 -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/objenesis.jar -C target/classes .
%mvn_artifact objenesis.pom target/objenesis.jar
%install
%mvn_install
%check
jar tf target/objenesis.jar | grep -Fx 'org/objenesis/ObjenesisStd.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
