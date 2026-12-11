# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           findbugs-annotations
Version:        3.0.1
Release:        %autorelease
Summary:        FindBugs source and class-file annotations
License:        LGPL-2.1-or-later
URL:            https://github.com/findbugsproject/findbugs/
#!RemoteAsset:  sha256:33cfbc626685ee3bcd6fcb1c4e74f2bacf94d9e46a9d494bb594eac08054992c
Source0:        https://maven.aliyun.com/repository/central/com/google/code/findbugs/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:0f206795fd859a8e150af1294fe24e06d96267b5f2b8d2feb36156fc3e506b0f
Source1:        https://maven.aliyun.com/repository/central/com/google/code/findbugs/%{name}/%{version}/%{name}-%{version}.pom
#!RemoteAsset:  sha256:20e50fe7aae3e56378ebf0417d9de904f55a0e61e4df315333e632a4d3555d95
Source2:        https://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  unzip

%description
Annotations from the FindBugs static analyzer for recording nullability,
cleanup requirements and diagnostic controls.

%prep
%autosetup -c -T
install -d src/main/java
unzip -q %{SOURCE0} 'edu/umd/cs/findbugs/annotations/*.java' -d src/main/java
cp -p %{SOURCE1} pom.xml
# The release POM builds from the source tree of the full analyzer.
%pom_remove_parent
%pom_xpath_remove pom:project/pom:build
install -Dpm 0644 %{SOURCE2} src/main/resources/META-INF/LICENSE

%check
jar tf target/%{name}-%{version}.jar > target/jar-contents
grep -Fx edu/umd/cs/findbugs/annotations/SuppressFBWarnings.class target/jar-contents

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
