# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jsvg
Version:        2.2.0
Release:        %autorelease
Summary:        SVG renderer for Java2D
License:        MIT
URL:            https://github.com/weisJ/jsvg
VCS:            git:https://github.com/weisJ/jsvg.git
#!RemoteAsset:  sha256:ed5d8b90e055522ffd0e954107e009cad407182fe4f06562244427a219e69442
Source0:        https://codeload.github.com/weisJ/jsvg/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:b13b1a439e8d7cf034ba2fe964e622ea7d03f97a80bca357e72480c0c71a7a1d
Source1:        https://maven.aliyun.com/repository/central/com/github/weisj/jsvg/%{version}/jsvg-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
JSVG parses SVG documents and renders them with the Java2D graphics API.
It can be used to paint scalable icons in Swing applications.

%prep
%autosetup

%build
# Run the upstream sealed class processor on the core module.
cp=$(xmvn-resolve -c biz.aQute.bnd:biz.aQute.bndlib com.google.errorprone:error_prone_annotations     org.jetbrains:annotations org.osgi:osgi.annotation)
find annotations{,-processor}/src/main/java -name '*.java' | sort > processor.list
javac --release 17 -encoding UTF-8 -cp "$cp" -d processor @processor.list
find jsvg/src/main/java -name '*.java' | sort > jsvg.list
javac --release 17 -encoding UTF-8 -cp "processor:$cp" -processorpath "processor:$cp"     -processor com.github.weisj.jsvg.annotations.processor.SealedClassProcessor     -d classes @jsvg.list
jar --create --file jsvg.jar -C classes .

%install
%mvn_artifact %{SOURCE1} jsvg.jar
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
