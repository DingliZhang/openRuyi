# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           netty-jni-util
Version:        0.0.10.Final
Release:        %autorelease
Summary:        Shared C sources for Netty JNI bindings
License:        Apache-2.0
URL:            https://github.com/netty/netty-jni-util
VCS:            git:https://github.com/netty/netty-jni-util.git
#!RemoteAsset:  sha256:d82db18182ff94c6bce9d5d4b191d9468a11b5d668fd063fb6f4148965ff798e
Source0:        https://codeload.github.com/netty/netty-jni-util/tar.gz/refs/tags/netty-jni-util-%{version}#/netty-jni-util-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
Netty's JNI libraries build these shared C sources into their native code.
Maven consumers use the sources classifier to obtain the C files and headers.

%prep
%autosetup -n netty-jni-util-netty-jni-util-%{version}
%pom_xpath_remove pom:parent
%pom_xpath_set pom:packaging pom
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :build-helper-maven-plugin
%pom_remove_plugin :maven-source-plugin

# Package the upstream C sources at the paths used by the Netty reactors.
%pom_xpath_inject 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-jar-plugin"]' '<executions><execution><id>attach-sources</id><phase>package</phase><goals><goal>jar</goal></goals><configuration><classesDirectory>${project.basedir}/src/main/c</classesDirectory><classifier>sources</classifier></configuration></execution></executions>'

%check
jar tf target/netty-jni-util-%{version}-sources.jar > source-contents
grep -Fx 'netty_jni_util.c' source-contents
grep -Fx 'netty_jni_util.h' source-contents

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
