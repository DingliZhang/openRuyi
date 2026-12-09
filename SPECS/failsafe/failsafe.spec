# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           failsafe
Version:        2.4.4
Release:        %autorelease
Summary:        Failsafe fault-tolerance library
License:        Apache-2.0
URL:            https://failsafe-lib.com/
#!RemoteAsset:  sha256:78e7a8abaa631de1216d9041821182c9859374e0b769a4c7cf2c30fe11ee69f2
Source0:        https://maven.aliyun.com/repository/central/net/jodah/failsafe/%{version}/failsafe-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Source2:        failsafe.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Failsafe fault-tolerance library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/failsafe.jar -C target/classes .
%mvn_artifact %{SOURCE2 if x['licsrc']=='remote' else '%SOURCE1'} target/failsafe.jar

%install
%mvn_install

%check
jar tf target/failsafe.jar | grep -Fx 'net/jodah/failsafe/Failsafe.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
