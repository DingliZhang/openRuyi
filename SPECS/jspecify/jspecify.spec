# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jspecify
Version:        1.0.0
Release:        %autorelease
Summary:        JSpecify annotations for Java nullness analysis
License:        Apache-2.0
URL:            https://jspecify.dev/
VCS:            git:https://github.com/jspecify/jspecify.git
#!RemoteAsset:  sha256:ea6b464eb6c720362c4cc9887739108f392dde5bb7805111a892f00a921c3fa1
Source0:        https://github.com/jspecify/jspecify/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# Use the Aliyun Maven Central mirror for the release POM.
#!RemoteAsset:  sha256:cdab929a3b95211f43d2090c5e2d0dfe8465960e378bc32b35841dab324433a6
Source1:        https://maven.aliyun.com/repository/central/org/jspecify/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch

BuildRequires:  maven-local

%description
JSpecify provides annotations for expressing Java type nullness contracts
consumed by compilers and static analysis tools.

%prep
%autosetup

%build
install -d target/classes/META-INF target/java9
find src/main/java -type f -name '*.java' -print | LC_ALL=C sort > target/sources
# Match the upstream build, which uses ElementType.MODULE with Java 8 bytecode.
javac -source 8 -target 8 -encoding UTF-8 -d target/classes @target/sources
javac --release 9 --patch-module org.jspecify=target/classes \
    -d target/java9 src/java9/java/module-info.java
install -pm 0644 LICENSE target/classes/META-INF/
jar --create --file target/%{name}.jar -C target/classes . --release 9 -C target/java9 .
%mvn_artifact %{SOURCE1} target/%{name}.jar

%install
%mvn_install

%check
jar --describe-module --file target/%{name}.jar --release 9 > module-info
grep -F 'exports org.jspecify.annotations' module-info

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
