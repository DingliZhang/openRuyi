# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           error-prone-annotations
Version:        2.36.0
Release:        %autorelease
Summary:        Annotations used by the Error Prone Java analyzer
License:        Apache-2.0
URL:            https://errorprone.info/
VCS:            git:https://github.com/google/error-prone.git
#!RemoteAsset:  sha256:086fdd7c6d43964f6330c797bc08f39f0921a3fcef43b88dcd79c9906d920ddb
Source0:        https://github.com/google/error-prone/archive/refs/tags/v%{version}.tar.gz#/error-prone-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

%description
Error Prone annotations express API contracts and provide hints to Java
compilers and code analysis tools.

%prep
%autosetup -n error-prone-%{version}

%pom_remove_parent annotations
%pom_xpath_inject pom:project '<groupId>com.google.errorprone</groupId><version>%{version}</version>' annotations
%pom_xpath_remove "pom:project/pom:dependencies|pom:project/pom:build" annotations

%build
install -d target/classes/META-INF target/java9
find annotations/src/main/java -type f -name '*.java' ! -name module-info.java -print | \
    LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
javac --release 9 --patch-module com.google.errorprone.annotations=target/classes \
    -d target/java9 annotations/src/main/java/module-info.java
install -pm 0644 COPYING target/classes/META-INF/
jar --create --file target/%{name}.jar -C target/classes . --release 9 -C target/java9 .
%mvn_artifact annotations/pom.xml target/%{name}.jar

%install
%mvn_install

%check
jar --describe-module --file target/%{name}.jar --release 9 > module-info
grep -F 'exports com.google.errorprone.annotations' module-info

%files -f .mfiles
%doc README.md
%license COPYING

%changelog
%autochangelog
