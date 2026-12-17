# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hk2-2
Version:        2.6.1
Release:        %autorelease
Summary:        GlassFish dependency injection framework
License:        EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/eclipse-ee4j/glassfish-hk2
VCS:            git:https://github.com/eclipse-ee4j/glassfish-hk2.git
#!RemoteAsset:  sha256:a75ae6c18e2eac63f051ed08f834773bd78283d35ccb62ebe13f71980f3f0e81
Source0:        https://codeload.github.com/eclipse-ee4j/glassfish-hk2/tar.gz/refs/tags/%{version}#/glassfish-hk2-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(aopalliance:aopalliance)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)
BuildRequires:  mvn(org.glassfish.hk2:osgi-resource-locator)
BuildRequires:  mvn(org.javassist:javassist)

%description
HK2 implements dependency injection and dynamic service discovery.
This package provides its API, utilities and service locator for Java
applications including Jersey.

%package -n osgiversion-maven-plugin
Summary:        Maven plugin for computing OSGi bundle versions

%description -n osgiversion-maven-plugin
The HK2 version plugin converts Maven versions to OSGi bundle versions.
It sets the project.osgi.version property used to generate manifests.

%prep
%autosetup -n glassfish-hk2-%{version}
%pom_xpath_remove "pom:modules/pom:module[not(.='maven-plugins' or .='hk2-utils' or .='hk2-api' or .='hk2-locator')]"
%pom_xpath_remove "pom:project/pom:modules/pom:module[.!='osgiversion-maven-plugin']" maven-plugins
%pom_xpath_inject pom:project/pom:properties '<maven.compiler.release>8</maven.compiler.release>'
%pom_remove_plugin :maven-enforcer-plugin

# HK2 2.6.1 manages the exact same plugin twice.
%pom_xpath_remove "pom:pluginManagement/pom:plugins/pom:plugin[pom:artifactId='depends-maven-plugin'][2]"

# Felix maintains the org.apache.maven.shared.osgi converter in its bundle plugin.
%pom_change_dep org.apache.maven.shared:maven-osgi org.apache.felix:maven-bundle-plugin:any maven-plugins/osgiversion-maven-plugin
%pom_add_dep org.apache.maven:maven-core::provided maven-plugins/osgiversion-maven-plugin
%pom_add_dep org.codehaus.plexus:plexus-utils maven-plugins/osgiversion-maven-plugin

# The external HK2 modules repackage the standard JSR 330 and AOP
# Alliance interfaces. Use their existing distribution bundles.
%pom_change_dep org.glassfish.hk2.external:jakarta.inject javax.inject:javax.inject:any hk2-utils hk2-api hk2-locator
%pom_change_dep org.glassfish.hk2.external:aopalliance-repackaged aopalliance:aopalliance:any hk2-api hk2-locator

# Let Bean Validation discover the application's optional provider
# with the caller's context class loader.
%pom_remove_dep :hibernate-validator hk2-utils
%pom_remove_dep :jboss-logging hk2-utils
%pom_remove_dep :classmate hk2-utils
sed -i '/import org.hibernate.validator.HibernateValidator;/d; /setContextClassLoader(HibernateValidator.class/d' \
    hk2-utils/src/main/java/org/glassfish/hk2/utilities/general/ValidatorUtilities.java

%mvn_package :maven-plugins plugin
%mvn_package :osgiversion-maven-plugin plugin

chmod a-x LICENSE.md README.md
sed -i 's/\r$//' LICENSE.md

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%files -n osgiversion-maven-plugin -f .mfiles-plugin
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
