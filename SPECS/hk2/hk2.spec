# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hk2
Version:        4.0.3
Release:        %autorelease
Summary:        HK2 dependency injection for Jakarta applications
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/eclipse-ee4j/glassfish-hk2
VCS:            git:https://github.com/eclipse-ee4j/glassfish-hk2.git
#!RemoteAsset:  sha256:bd10d48e39b738aa2273eaaf52ff0ff400e3c49b0bb378e2c522b901f91065a7
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-hk2/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(aopalliance:aopalliance)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.hk2:osgi-resource-locator)
BuildRequires:  mvn(org.glassfish.hk2:osgiversion-maven-plugin)
BuildRequires:  mvn(org.javassist:javassist)

%description
HK2 4 supplies services, injection utilities and a service locator
using the jakarta.inject interfaces.

%prep
%autosetup -n glassfish-hk2-%{version}
%pom_xpath_remove "pom:project/pom:modules/pom:module[not(.='project' or .='hk2-utils' or .='hk2-api' or .='hk2-locator')]"
%pom_remove_plugin :maven-enforcer-plugin

# Resolve the OSGi version plugin from the system HK2 package.
%pom_xpath_set "pom:plugin[pom:artifactId='osgiversion-maven-plugin']/pom:version" any
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 hk2-utils hk2-locator
%pom_change_dep jakarta.validation:jakarta.validation-api ::3 hk2-utils

# Use the distribution AOP Alliance API instead of the repackaged bundle.
%pom_change_dep org.glassfish.hk2.external:aopalliance-repackaged aopalliance:aopalliance:any hk2-api hk2-locator

# Let Bean Validation discover the application's optional provider
# with the caller's context class loader.
%pom_remove_dep :hibernate-validator hk2-utils
%pom_remove_dep :jboss-logging hk2-utils
%pom_remove_dep :classmate hk2-utils
sed -i '/import org.hibernate.validator.HibernateValidator;/d; /setContextClassLoader(HibernateValidator.class/d' \
    hk2-utils/src/main/java/org/glassfish/hk2/utilities/general/ValidatorUtilities.java

%mvn_compat_version org.glassfish.hk2:* 4 %{version}

chmod a-x LICENSE.md README.md
sed -i 's/\r$//' LICENSE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
