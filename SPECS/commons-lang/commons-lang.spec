# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-lang
Version:        2.6
Release:        %autorelease
Summary:        Apache Commons Lang utility classes
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-lang/
VCS:            git:https://github.com/apache/commons-lang.git
#!RemoteAsset:  sha256:66c2760945cec226f26286ddf3f6ffe38544c4a69aade89700a9a689c9b92380
Source0:        https://maven.aliyun.com/repository/central/commons-lang/%{name}/%{version}/%{name}-%{version}-sources.jar
Source1:        commons-lang.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Commons Lang provides helper classes for strings, numbers, objects, and other
core Java types. This is the legacy commons-lang 2.x API required by older
Maven plugins.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE
cp -p META-INF/NOTICE.txt NOTICE

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: commons.lang
Implementation-Version: %{version}
MANIFEST
jar --create --file target/%{name}.jar --manifest target/manifest.mf -C target/classes .
%mvn_compat_version commons-lang:commons-lang %{version}
%mvn_artifact %{SOURCE1} target/%{name}.jar

%install
%mvn_install

%check
jar tf target/%{name}.jar | grep -Fx 'org/apache/commons/lang/StringUtils.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
