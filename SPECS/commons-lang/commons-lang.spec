# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           commons-lang
Version:        2.6
Release:        %autorelease
Summary:        Apache Commons Lang 2 utility classes
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-lang/
VCS:            git:https://github.com/apache/commons-lang.git
#!RemoteAsset:  sha256:66c2760945cec226f26286ddf3f6ffe38544c4a69aade89700a9a689c9b92380
Source0:        %{maven_central_mirror}/commons-lang/%{name}/%{version}/%{name}-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Apache Commons Lang 2 provides legacy utility classes used by older Apache
Hadoop ecosystem components. The legacy org.apache.commons.lang.enum package is omitted because its keyword-named package cannot be compiled by modern javac; current consumers use the remaining Commons Lang API.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}

%build
install -d target/classes
find org -type f -name '*.java' ! -path 'org/apache/commons/lang/enum/*' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding ISO-8859-1 -d target/classes @target/sources
cp -p META-INF/LICENSE.txt META-INF/NOTICE.txt target/classes/
jar --create --file target/commons-lang.jar -C target/classes .
cat > commons-lang.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>commons-lang</groupId><artifactId>commons-lang</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact commons-lang.pom target/commons-lang.jar

%install
%mvn_install

%check
jar tf target/commons-lang.jar | grep -Fx 'org/apache/commons/lang/StringUtils.class'

%files -f .mfiles
%license META-INF/LICENSE.txt
%doc META-INF/NOTICE.txt

%changelog
%autochangelog
