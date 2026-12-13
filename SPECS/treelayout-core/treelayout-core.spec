# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           treelayout-core
Version:        1.0.3
Release:        %autorelease
Summary:        Compute compact tree layouts in Java
License:        BSD-3-Clause
URL:            https://github.com/abego/treelayout
VCS:            git:https://github.com/abego/treelayout.git
#!RemoteAsset:  sha256:fc39443f87bcf98b72f90ea9f8d9bd8a9cafe49ac767f20a2f2531823a3cb711
Source0:        https://codeload.github.com/abego/treelayout/tar.gz/refs/tags/v%{version}#/treelayout-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -f org.abego.treelayout/pom.xml -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:7)
BuildRequires:  unzip

%description
TreeLayout computes node positions for two-dimensional tree diagrams.
The core library works independently of any graphics toolkit.

%prep
%autosetup -n treelayout-%{version}
# Java 5 bytecode is no longer supported by the distribution compiler.
sed -i 's|<source>1.5</source>|<source>8</source>|; s|<target>1.5</target>|<target>8</target>|' \
    org.abego.treelayout/pom.xml

%check
archive=org.abego.treelayout/target/org.abego.treelayout.core-%{version}.jar
jar tf "$archive" > contents
grep -Fx org/abego/treelayout/TreeLayout.class contents
unzip -p "$archive" META-INF/MANIFEST.MF | grep -F 'Bundle-SymbolicName: org.abego.treelayout.core'
test -s org.abego.treelayout/target/surefire-reports/TEST-org.abego.treelayout.TreeLayoutTest.xml

%files -f .mfiles
%doc README.md org.abego.treelayout/CHANGES.txt
%license org.abego.treelayout/src/LICENSE.TXT

%changelog
%autochangelog
