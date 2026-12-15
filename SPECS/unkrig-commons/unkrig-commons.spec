# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Release commit for 1.2.19. Upstream does not tag releases.
%global commit fb92964dd4c65c1f9ea7b4de9f33552008fc4ee7

Name:           unkrig-commons
Version:        1.2.19
Release:        %autorelease
Summary:        Null analysis annotations and JUnit helpers from Arno Unkrig
License:        BSD-3-Clause
URL:            https://github.com/aunkrig/commons
VCS:            git:https://github.com/aunkrig/commons.git
#!RemoteAsset:  sha256:43c6fc1ef27c16e7e9766e0a6f7e1696f6fdc423e203bfbbe2d426417e9cadb4
Source0:        https://codeload.github.com/aunkrig/commons/tar.gz/%{commit}#/commons-%{commit}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  commons-parent/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
Null analysis annotations for Java programs and assertion utilities
for checking diagnostic output with JUnit.

%prep
%autosetup -n commons-%{commit}
# JDisasm uses these two modules. The other libraries have separate consumers.
%pom_xpath_remove '/pom:project/pom:modules/pom:module[. != "../commons-nullanalysis" and . != "../commons-junit4"]' commons-parent
%pom_remove_plugin :nexus-staging-maven-plugin commons-parent
%pom_remove_plugin :maven-source-plugin commons-parent
%pom_remove_plugin :maven-javadoc-plugin commons-parent

# Include upstream runner tests whose names end in Test2.
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin commons-junit4 '<configuration><includes><include>**/*Test*.java</include></includes></configuration>'

# The JUnit runners use the Windows launcher and a developer's local JDK.
sed -i 's,/bin/java.exe,/bin/java,' commons-junit4/src/main/java/de/unkrig/commons/junit4/runner/JreTestClassRunner.java
sed -i 's,c:/Program Files/Java/jdk-11.0.1,%{_jvmdir}/default-java,' \
    commons-junit4/src/test/java/de/unkrig/commons/junit4/runner/test/JreTestClassRunnerTest2.java

# The license is distributed in the source headers.
sed -n '1,/^ \*\//p' commons-nullanalysis/src/main/java/de/unkrig/commons/nullanalysis/Nullable.java > LICENSE
grep -h 'Copyright (c)' $(find commons-junit4/src/main -name '*.java') | sort -u >> LICENSE

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
