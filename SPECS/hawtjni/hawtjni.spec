# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           hawtjni
Version:        1.18
Release:        %autorelease
Summary:        Generate JNI bindings from annotated Java classes
# The bundled Windows stdint.h explicitly permits endorsement in clause 3.
License:        Apache-2.0 AND EPL-1.0 AND LicenseRef-Chemeris-stdint
URL:            https://fusesource.github.io/hawtjni/
VCS:            git:https://github.com/fusesource/hawtjni.git
#!RemoteAsset:  sha256:b06633e842016398bd41036de5cfc42805d08cdf7e7077a428eb898523b546d6
Source0:        https://codeload.github.com/fusesource/%{name}/tar.gz/refs/tags/%{name}-project-%{version}#/%{name}-%{name}-project-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc-c++
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.maven:maven-archiver)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-compat)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.xbean:xbean-finder)
BuildRequires:  mvn(org.codehaus.plexus:plexus-archiver)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-io)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.fusesource:fusesource-pom:pom:)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)

%description
HawtJNI generates JNI glue code from Java classes and annotations.

%package runtime
Summary:        Annotations and native library loader for HawtJNI
License:        EPL-1.0

%description runtime
Runtime classes needed by applications using HawtJNI bindings.

%package -n maven-hawtjni-plugin
Summary:        Generate, build and package native libraries with Maven
License:        Apache-2.0
Requires:       autoconf
Requires:       automake
Requires:       libtool
Requires:       make

%description -n maven-hawtjni-plugin
Maven goals for generating JNI sources, compiling native code and
packaging the resulting native libraries.

%prep
%autosetup -n %{name}-%{name}-project-%{version}
%pom_remove_plugin :maven-eclipse-plugin
%pom_remove_plugin :maven-javadoc-plugin hawtjni-runtime
%pom_remove_plugin :maven-shade-plugin hawtjni-generator hawtjni-example
%pom_change_dep :maven-project org.apache.maven:maven-core hawtjni-maven-plugin
%pom_change_dep :maven-artifact-manager org.apache.maven:maven-compat hawtjni-maven-plugin
%pom_change_dep log4j:log4j ch.qos.reload4j:reload4j hawtjni-example

# ReflectField uses StringUtils. The dependency is commented out upstream.
%pom_add_dep org.apache.commons:commons-lang3 hawtjni-generator
sed -i 's/org.apache.commons.lang.StringUtils/org.apache.commons.lang3.StringUtils/' \
    hawtjni-generator/src/main/java/org/fusesource/hawtjni/generator/model/ReflectField.java

# Run the native example against the plugin built in this reactor.
%pom_xpath_remove pom:configuration/pom:downloadUrl hawtjni-example
sed -i '/^#include <stdlib.h>/a #include <stdint.h>' hawtjni-example/src/main/native-package/src/foo.h
%mvn_package :hawtjni-example __noinstall
%mvn_package :hawtjni-runtime runtime
%mvn_package :hawtjni-maven-plugin maven-hawtjni-plugin

%files -f .mfiles
%doc readme.md changelog.md
%license license.txt notice.md hawtjni-generator/src/main/resources/windows/stdint.h

%files runtime -f .mfiles-runtime
%license license.txt notice.md

%files -n maven-hawtjni-plugin -f .mfiles-maven-hawtjni-plugin
%license license.txt notice.md

%changelog
%autochangelog
