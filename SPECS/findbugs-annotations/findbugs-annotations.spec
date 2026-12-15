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
VCS:            git:https://github.com/findbugsproject/findbugs.git
#!RemoteAsset:  sha256:77d119f147f11bd898e856317a0d24aac2ddf3b79459ba3b6a0e9b74ae88fff8
Source0:        https://codeload.github.com/findbugsproject/findbugs/tar.gz/refs/tags/%{version}#/findbugs-%{version}.tar.gz
#!RemoteAsset:  sha256:0f206795fd859a8e150af1294fe24e06d96267b5f2b8d2feb36156fc3e506b0f
Source1:        https://maven.aliyun.com/repository/central/com/google/code/findbugs/%{name}/%{version}/%{name}-%{version}.pom
Source2:        COPYING.LESSER
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)

%description
Annotations from the FindBugs static analyzer for recording nullability,
cleanup requirements and diagnostic controls.

%prep
%autosetup -n findbugs-%{version}
install -d src/main/java/edu/umd/cs/findbugs
cp -a findbugs/src/java/edu/umd/cs/findbugs/annotations src/main/java/edu/umd/cs/findbugs/
# The analyzer owns the compile-time constants used in annotation defaults.
for owner in Priorities BugRanker; do
    sed -nE "s/.*static final int ([A-Z_]+) = ([0-9]+);.*/s|$owner[.]\1\\\\b|\2|g/p" \
        "findbugs/src/java/edu/umd/cs/findbugs/$owner.java" > "$owner.sed"
    sed -i -e "/import edu.umd.cs.findbugs.$owner;/d" -f "$owner.sed" \
        src/main/java/edu/umd/cs/findbugs/annotations/*.java
done
cp -p %{SOURCE1} pom.xml
# The release POM builds from the source tree of the full analyzer.
%pom_remove_parent
%pom_xpath_remove pom:project/pom:build
install -Dpm 0644 %{SOURCE2} src/main/resources/META-INF/LICENSE

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
