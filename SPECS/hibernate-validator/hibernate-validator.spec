# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hibernate-validator
Version:        9.2.0.Final
Release:        %autorelease
Summary:        Jakarta Validation reference implementation
License:        Apache-2.0
URL:            https://github.com/hibernate/hibernate-validator
VCS:            git:https://github.com/hibernate/hibernate-validator.git
#!RemoteAsset:  sha256:5884aeacb6e71295eb12fb612b68c68bc17e544fe85acfca81505ca07aab97d4
Source0:        https://codeload.github.com/hibernate/hibernate-validator/tar.gz/refs/tags/%{version}#/hibernate-validator-%{version}.tar.gz
#!RemoteAsset:  sha256:99b6292e577bb5101f7325ba6dcfcf58d22b70bb86eebd789463e501bb3e43a1
Source1:        https://maven.aliyun.com/repository/central/org/hibernate/validator/hibernate-validator/%{version}/hibernate-validator-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:classmate)
BuildRequires:  mvn(com.thoughtworks.paranamer:paranamer)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(javax.money:money-api)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.hibernate.accessor:hibernate-accessor)
BuildRequires:  mvn(org.jboss.logging:jboss-logging)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-annotations)
BuildRequires:  mvn(org.jboss.logging:jboss-logging-processor)
BuildRequires:  mvn(org.openjfx:javafx-base)

%description
Hibernate Validator checks annotations, XML constraints and programmatic
rules on Java objects. The engine targets Jakarta Validation 3.1.

%prep
%autosetup -n hibernate-validator-%{version}
# Develocity publishes build scans outside the offline build environment.
rm .mvn/extensions.xml
cp -a engine/src/main/. src/main/
cp -p %{SOURCE1} pom.xml
# Include the schemas used to validate XML configuration and mapping files.
cp -p src/main/xsd/*.xsd license.txt src/main/resources/META-INF/
%pom_add_dep org.jboss.logging:jboss-logging-processor:any:provided
%pom_add_plugin :maven-compiler-plugin . '
    <configuration>
        <annotationProcessors>
            <annotationProcessor>org.jboss.logging.processor.apt.LoggingToolsProcessor</annotationProcessor>
        </annotationProcessors>
    </configuration>'
# The javax.validation consumers still use the unqualified coordinate.
%mvn_compat_version org.hibernate.validator:hibernate-validator 9 %{version}

%files -f .mfiles
%doc README.md
%license license.txt

%changelog
%autochangelog
