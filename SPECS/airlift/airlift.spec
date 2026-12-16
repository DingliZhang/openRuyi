# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           airlift
Version:        0.201
Release:        %autorelease
Summary:        Presto configuration, logging and statistics libraries
License:        Apache-2.0
URL:            https://github.com/prestodb/airlift
VCS:            git:https://github.com/prestodb/airlift.git
#!RemoteAsset:  sha256:94c01da6d7e3545e8c1e3ced6f725a23247fe5a1948f53e3f4be5b1e8b797889
Source0:        https://codeload.github.com/prestodb/airlift/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=11
BuildOption(build):  -am
BuildOption(build):  -pl
BuildOption(build):  :stats,:configuration

BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(com.facebook.airlift:airbase:pom:)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(io.airlift:slice)
BuildRequires:  mvn(io.airlift:units)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.hdrhistogram:HdrHistogram)
BuildRequires:  mvn(org.hibernate.validator:hibernate-validator)
BuildRequires:  mvn(org.openjdk.jol:jol-core)
BuildRequires:  mvn(org.testng:testng)
BuildRequires:  mvn(org.weakref:jmxutils)

%description
The Presto fork of Airlift provides Java configuration binding, validation,
logging and statistical counters used in Presto storage connectors.

%prep
%autosetup
%pom_remove_plugin :modernizer-maven-plugin configuration
%pom_add_dep javax.annotation:javax.annotation-api:any stats
# Use the system CGLIB and the distribution's Bean Validation provider.
%pom_change_dep cglib:cglib-nodep cglib:cglib:any configuration
%pom_change_dep org.apache.bval:bval-jsr org.hibernate.validator:hibernate-validator:any configuration
sed -i -e 's/org.apache.bval.jsr.ApacheValidationProvider/org.hibernate.validator.HibernateValidator/' \
    -e 's/ApacheValidationProvider.class/HibernateValidator.class/' \
    configuration/src/main/java/com/facebook/airlift/configuration/ConfigurationFactory.java
# JOL now reports object sizes as long.
sed -E -i 's/(ClassLayout[.]parseClass[(][^;]+[)][.]instanceSize[(][)])/Math.toIntExact(\1)/g' stats/src/main/java/com/facebook/airlift/stats/{,cardinality/}*.java

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
