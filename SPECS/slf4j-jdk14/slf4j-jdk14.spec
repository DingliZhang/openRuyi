# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           slf4j-jdk14
Version:        1.7.36
Release:        %autorelease
Summary:        SLF4J binding for java.util.logging
License:        MIT
URL:            https://www.slf4j.org/
VCS:            git:https://github.com/qos-ch/slf4j.git
#!RemoteAsset:  sha256:a2deaffa191c81abbf830d4060eb84129f31b9b3b945b7791344e8875b595286
Source0:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{version}#/slf4j-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -f slf4j-jdk14/pom.xml

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-parent:pom:)

%description
This binding routes SLF4J log records through the logging framework in the JDK.

%prep
%autosetup -n slf4j-v_%{version}
%pom_xpath_remove pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_xpath_set pom:properties/pom:required.jdk.version 8

# Compile the API test helpers from this release because the distribution
# ships no slf4j-api test JAR.
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:type='test-jar']" slf4j-jdk14
for helper in LoggerAccessingThread helpers/{BogoPerf,BubbleSort,MultithreadedInitializationTest,MyRandom}; do
    src=src/test/java/org/slf4j/$helper.java
    cp -p slf4j-api/$src slf4j-jdk14/$src
done

%check
jar tf slf4j-jdk14/target/%{name}-%{version}.jar > contents
grep -Fx org/slf4j/impl/JDK14LoggerAdapter.class contents
grep -Fx org/slf4j/impl/StaticLoggerBinder.class contents

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
