# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           gson
Version:        2.13.2
Release:        %autorelease
Summary:        Google Gson JSON library
License:        Apache-2.0
URL:            https://github.com/google/gson
#!RemoteAsset:  sha256:058974b69cb7b0a04712278e11870e84ee8cd8fb5f551bd8401e72ba6638bfef
Source0:        https://maven.aliyun.com/repository/central/com/google/code/gson/gson/%{version}/gson-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Source2:        gson.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)

%description
Google Gson JSON library built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve com.google.errorprone:error_prone_annotations)" -d target/classes @target/sources
jar --create --file target/gson.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/gson.jar

%install
%mvn_install

%check
jar tf target/gson.jar | grep -Fx 'com/google/gson/Gson.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
