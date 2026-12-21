# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xbean
Version:        5.0.0
Release:        %autorelease
Summary:        Apache XBean annotation discovery, reflection and naming libraries
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://geronimo.apache.org/xbean/
VCS:            git:https://github.com/apache/geronimo-xbean.git
#!RemoteAsset:  sha256:657368e20ea9fbebc2b1a1be332d4e46c0b5896691c74baf1174f47ad37697f6
Source0:        https://codeload.github.com/apache/geronimo-xbean/tar.gz/refs/tags/%{name}-%{version}#/geronimo-%{name}-%{name}-%{version}.tar.gz
# Compile-only Equinox service interface, EPL-2.0.
#!RemoteAsset:  sha256:393b8fddb19e8ea9c9f954e91436faf1e2d007188bf547193c3ec81f49f1b049
Source1:        https://raw.githubusercontent.com/eclipse-equinox/equinox/R4_37/bundles/org.eclipse.osgi/supplement/src/org/eclipse/osgi/service/urlconversion/URLConverter.java
BuildArch:      noarch
BuildSystem:    maven

# Delegate the OSGi Core 6 service factory and service object APIs.
Patch2000:      2000-delegate-osgi-6-service-methods.patch
# Read bootstrap class resources with the system loader.
Patch2001:      2001-load-bootstrap-class-resources.patch
# Try the other static factories for values rejected by InetAddress.ofLiteral.
Patch2002:      1000-try-remaining-static-factories.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -pl
BuildOption(build):  :xbean-finder,:xbean-reflect,:xbean-naming
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache:apache:pom:39)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.geronimo.genesis:genesis-enforcer-rules)
BuildRequires:  mvn(org.apache.geronimo.genesis:genesis-java8-flava:pom:)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
XBean provides class and annotation discovery, OSGi bundle access, a
naming service and reflection helpers for dependency injection containers.
It also provides the relocated ASM library used by Spark and Chill.

%prep
%autosetup -p1 -n geronimo-%{name}-%{name}-%{version}
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_dep junit:junit
# Equinox exports this optional OSGi service at runtime. Only the interface
# is needed for compilation. The bundle exports XBean packages exclusively.
%pom_remove_dep :org.eclipse.osgi xbean-bundleutils
install -Dpm 0644 %{SOURCE1} \
    xbean-bundleutils/src/main/java/org/eclipse/osgi/service/urlconversion/URLConverter.java
%pom_change_dep :commons-logging-api commons-logging:commons-logging xbean-reflect
# Advertise the actual ASM version in the shaded bundle's OSGi manifest.
asm_version="$(rpm -q --qf '%%{VERSION}' --whatprovides 'mvn(org.ow2.asm:asm)')"
%pom_xpath_set pom:properties/pom:asm.version "$asm_version"
%pom_xpath_set "pom:dependency[pom:groupId='org.ow2.asm']/pom:version" any xbean-asm-util xbean-asm9-shaded xbean-finder xbean-reflect
%pom_xpath_set pom:createSourcesJar false xbean-asm9-shaded
# Only the shade plugin should copy the ASM utility classes.
%pom_add_plugin org.apache.felix:maven-bundle-plugin xbean-asm9-shaded '
    <configuration><excludeDependencies>true</excludeDependencies></configuration>'
cp %{_licensedir}/objectweb-asm/LICENSE.txt LICENSE-asm

# Keep the ASM utilities in their own bundles, shared by finder and reflect.
%pom_xpath_remove "pom:instructions/pom:Private-Package" xbean-finder xbean-reflect
%pom_xpath_remove "pom:dependency[pom:groupId='org.ow2.asm']/pom:scope" xbean-finder
%pom_xpath_remove "pom:dependency[pom:artifactId='xbean-asm9-shaded']/pom:optional" xbean-reflect
%pom_xpath_remove "pom:dependency[pom:artifactId='xbean-asm9-shaded']/pom:scope" xbean-reflect

%files -f .mfiles
%doc README.adoc
%license LICENSE NOTICE LICENSE-asm

%changelog
%autochangelog
