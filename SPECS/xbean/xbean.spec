# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xbean
Version:        4.31
Release:        %autorelease
Summary:        Apache XBean annotation discovery, reflection and naming libraries
License:        Apache-2.0
URL:            https://geronimo.apache.org/xbean/
VCS:            git:https://github.com/apache/geronimo-xbean.git
#!RemoteAsset:  sha256:c67b186c4253c63116927b5070318114cfb94ee0651a032e525e11d1dee91b0f
Source0:        https://codeload.github.com/apache/geronimo-xbean/tar.gz/refs/tags/%{name}-%{version}#/geronimo-%{name}-%{name}-%{version}.tar.gz
# Compile-only Equinox service interface, EPL-2.0.
#!RemoteAsset:  sha256:393b8fddb19e8ea9c9f954e91436faf1e2d007188bf547193c3ec81f49f1b049
Source1:        https://raw.githubusercontent.com/eclipse-equinox/equinox/R4_37/bundles/org.eclipse.osgi/supplement/src/org/eclipse/osgi/service/urlconversion/URLConverter.java
Patch2000:      2000-delegate-osgi-6-service-methods.patch
Patch2001:      2001-load-bootstrap-class-resources.patch
Patch2002:      2002-try-remaining-static-factories.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -pl :xbean-finder,:xbean-reflect,:xbean-naming -am

BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache:apache:pom:18)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.geronimo.genesis:genesis-enforcer-rules)
BuildRequires:  mvn(org.apache.geronimo.genesis:genesis-java8-flava:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
XBean provides class and annotation discovery, OSGi bundle access, a
naming service and reflection helpers for dependency injection containers.

%prep
%autosetup -p1 -n geronimo-%{name}-%{name}-%{version}
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-source-plugin
# Equinox exports this optional OSGi service at runtime. Only the interface
# is needed for compilation. The bundle exports XBean packages exclusively.
%pom_remove_dep :org.eclipse.osgi xbean-bundleutils
install -Dpm 0644 %{SOURCE1} \
    xbean-bundleutils/src/main/java/org/eclipse/osgi/service/urlconversion/URLConverter.java
%pom_change_dep :commons-logging-api commons-logging:commons-logging xbean-reflect
%pom_xpath_set pom:properties/pom:asm.version any
# Both parameter name loaders can use system ASM and XBean's ASM utilities.
%pom_change_dep :xbean-asm9-shaded org.apache.xbean:xbean-asm-util xbean-reflect
sed -i -e 's/org.apache.xbean.asm9.shade.commons/org.apache.xbean.asm9.original.commons/' \
    -e 's/^import org.apache.xbean.asm9\./import org.objectweb.asm./' \
    xbean-reflect/src/main/java/org/apache/xbean/recipe/XbeanAsmParameterNameLoader.java

# Use the single ASM utility bundle across the finder and reflection APIs.
# The packaged finder needs ASM at runtime for annotation discovery.
%pom_xpath_remove "pom:instructions/pom:Private-Package" xbean-finder xbean-reflect
%pom_xpath_remove "pom:dependency[pom:groupId='org.ow2.asm']/pom:scope" xbean-finder
%pom_xpath_remove "pom:dependency[pom:artifactId='xbean-asm-util']/pom:optional" xbean-reflect
%pom_xpath_remove "pom:dependency[pom:artifactId='xbean-asm-util']/pom:scope" xbean-reflect
sed -i -e '/org\.apache\.xbean\.asm9;resolution/c\                            org.apache.xbean.asm9.original.commons,' \
    -e '/org\.apache\.xbean\.asm9\..*;resolution/d' xbean-reflect/pom.xml

%files -f .mfiles
%doc README.adoc
%license LICENSE NOTICE

%changelog
%autochangelog
