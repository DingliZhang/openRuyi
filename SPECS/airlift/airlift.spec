# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift
Version:        0.233
Release:        %autorelease
Summary:        Presto configuration, logging and statistics libraries
License:        Apache-2.0
URL:            https://github.com/prestodb/airlift
VCS:            git:https://github.com/prestodb/airlift.git
#!RemoteAsset:  sha256:ed4e3336e7c7ee6dcc62bf2808bca4b8a0bba447939b397bcb50fc0f1e43b397
Source0:        https://codeload.github.com/prestodb/airlift/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :stats,:configuration

BuildRequires:  maven-local
BuildRequires:  mvn(com.facebook.airlift:airbase:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(io.airlift:slice)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(org.apache.tomcat:tomcat-jasper-el)
BuildRequires:  mvn(org.hibernate.validator:hibernate-validator:9)
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.openjdk.jol:jol-core)
BuildRequires:  mvn(org.testng:testng)
BuildRequires:  mvn(org.weakref:jmxutils)

%description
The Presto fork of Airlift provides Java configuration binding, validation,
logging and statistical counters used in Presto storage connectors.

%prep
%autosetup
# Maven reads extension declarations even in unselected generator modules.
%pom_remove_plugin :takari-lifecycle-plugin drift/drift-javadoc drift/drift-maven-plugin
%pom_remove_plugin :modernizer-maven-plugin configuration
%pom_remove_plugin :maven-dependency-plugin configuration
%pom_change_dep jakarta.validation:jakarta.validation-api ::3 configuration units
%pom_change_dep org.hibernate.validator:hibernate-validator ::9 configuration
%pom_change_dep org.glassfish:jakarta.el org.apache.tomcat:tomcat-jasper-el:any configuration
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 configuration stats concurrent

# JOL now reports object sizes as long.
sed -E -i 's/(ClassLayout[.]parseClass[(][^;]+[)][.]instanceSize[(][)])/Math.toIntExact(\1)/g' stats/src/main/java/com/facebook/airlift/stats/{,cardinality/}*.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
