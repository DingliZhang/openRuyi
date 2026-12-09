# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-diff-utils
Version:        4.16
Release:        %autorelease
Summary:        Java library for computing and applying text diffs
License:        Apache-2.0
URL:            https://github.com/java-diff-utils/java-diff-utils
VCS:            git:https://github.com/java-diff-utils/java-diff-utils.git
#!RemoteAsset:  sha256:1307a36819f8dac34187402947e2a9e850b9e7ce95dd5044524e4860c3378ab0
Source0:        https://maven.aliyun.com/repository/central/io/github/java-diff-utils/%{name}/%{version}/%{name}-%{version}-sources.jar
Source1:        java-diff-utils.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
DiffUtils is a Java library for computing differences between sequences,
applying patches, and generating unified diff output. It is embedded in the
Scala compiler.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE2} LICENSE

%build
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: io.github.javadiffutils
Implementation-Version: 4.16
MANIFEST
jar --create --file target/%{name}.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact %{SOURCE1} target/%{name}.jar

%install
%mvn_install

%check
jar tf target/%{name}.jar | grep -Fx 'com/github/difflib/DiffUtils.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
