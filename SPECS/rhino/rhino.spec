# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rhino
Version:        1.7.15
Release:        %autorelease
Summary:        JavaScript implementation written in Java
License:        MPL-2.0
URL:            https://github.com/mozilla/rhino
VCS:            git:https://github.com/mozilla/rhino.git
#!RemoteAsset:  sha256:0ec54affd63c43637b540e7ff98556ae59bfe57c54e8b8537ff4fc46fe7959ac
Source0:        https://codeload.github.com/mozilla/rhino/tar.gz/refs/tags/Rhino1_7_15_Release#/rhino-%{version}.tar.gz
#!RemoteAsset:  sha256:fc5cc95ec945d7509f1b36321393d55ecd1e075e62fe993c848bf31e6139030f
Source1:        https://maven.aliyun.com/repository/central/org/mozilla/rhino/%{version}/rhino-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipTests
BuildOption(build):  -Dmaven.test.skip=true
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
Rhino provides an ECMAScript interpreter and compiler, shell, tools
and APIs used to embed JavaScript in Java applications.

%prep
%autosetup -n rhino-Rhino1_7_15_Release

cp -p %{SOURCE1} pom.xml
mkdir -p src/main/{java,resources}
# Gradle groups the JavaScript engine, XML support and tools in rhino.jar.
for dir in src/org toolsrc/org xmlimplsrc/org; do
    cp -a "$dir" src/main/java/
done
find src/main/java -type f ! -name '*.java' -print0 | while IFS= read -r -d '' f; do
    install -Dpm 0644 "$f" "src/main/resources/${f#src/main/java/}"
done

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt NOTICE-tools.txt

%changelog
%autochangelog
