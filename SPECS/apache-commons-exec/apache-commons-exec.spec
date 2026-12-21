# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-exec
Version:        1.6.0
Release:        %autorelease
Summary:        Java library for executing external processes
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-exec/
VCS:            git:https://github.com/apache/commons-exec.git
#!RemoteAsset:  sha256:e9d64341f1f3dec8d7a9626d64a89e9c7e07eb173d842daba363929966a068b8
Source0:        https://archive.apache.org/dist/commons/exec/source/commons-exec-%{version}-src.tar.gz
Source1:        commons-exec.mf
Source2:        module-info.java
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Apache Commons Exec provides command parsing, stream handling, process
timeouts, and synchronous and asynchronous execution of external programs.

%prep
%autosetup -n commons-exec-%{version}-src

# The distribution builds the release JAR and its module descriptor directly.
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.commons</groupId>'
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt
sed 's/@VERSION@/%{version}/g' %{SOURCE1} > bundle.mf
%pom_xpath_inject pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId=\"'maven-jar-plugin'\"]/pom:configuration/pom:archive \
    '<manifestFile>bundle.mf</manifestFile>'

%build -a
install -d target/module
javac --release 9 --module-version %{version} \
    --patch-module org.apache.commons.exec=target/classes \
    -d target/module %{SOURCE2}
jar --update --file target/commons-exec-%{version}.jar \
    --release 9 -C target/module module-info.class

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
