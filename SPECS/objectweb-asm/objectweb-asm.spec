# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

%global tagver 9_11_1

Name:           objectweb-asm
Version:        9.11.1
Release:        %autorelease
Summary:        Java bytecode manipulation framework
License:        BSD-3-Clause
URL:            https://asm.ow2.io/
VCS:            git:https://gitlab.ow2.org/asm/asm.git
#!RemoteAsset:  sha256:1603bc9c84f159f0ea022ff1272a215133b10cccf7d19f0818f97733c9fe2b61
Source0:        https://gitlab.ow2.org/asm/asm/-/archive/ASM_%{tagver}/asm-ASM_%{tagver}.tar.gz
#!RemoteAsset:  sha256:11fbc3d89590bf8a8c76012d4588aa03aacf54fbacfbe94b1e765a77f86c219a
Source1:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm/%{version}/asm-%{version}.pom
#!RemoteAsset:  sha256:c3725048603f7c9c6891c252b95a5585320aa821a1e3c08ec00826c0b97d5ff7
Source2:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-tree/%{version}/asm-tree-%{version}.pom
#!RemoteAsset:  sha256:b5674a6a68018bb99b7b41e2cc39e5ecfa66cb5eab0f921821e5dabe6d416be1
Source3:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-analysis/%{version}/asm-analysis-%{version}.pom
#!RemoteAsset:  sha256:24e6c516ab9da57ad117369c8e915d106a3979cdb0ac41249010d7d5d7e55b01
Source4:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-commons/%{version}/asm-commons-%{version}.pom
#!RemoteAsset:  sha256:cbe4ff6d2c48c43f7f9a78a4f09222642bbf4da9d8060a42d290ad046182ad50
Source5:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-util/%{version}/asm-util-%{version}.pom
Source6:        asm.mf
Source7:        asm-tree.mf
Source8:        asm-analysis.mf
Source9:        asm-commons.mf
Source10:       asm-util.mf
Source11:       reactor-pom.xml
#!RemoteAsset:  sha256:8e174bf73b59be9e1337ffb585ebd05a09117f3fad5829e520b5e743213a084a
Source12:       https://maven.aliyun.com/repository/central/org/ow2/asm/asm-bom/%{version}/asm-bom-%{version}.pom
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif
BuildRequires:  mvn(org.ow2:ow2:pom:)
Requires:       mvn(org.ow2:ow2:pom:)

%description
ASM manipulates and analyzes Java class files. This package includes the
ASM core, tree, analysis, commons and util modules and their Maven BOM.

%prep
%autosetup -n asm-ASM_%{tagver}
cp -p %{SOURCE11} pom.xml
install -Dpm 0644 %{SOURCE12} asm-bom/pom.xml
for module in asm asm-tree asm-analysis asm-commons asm-util; do
    cp -p "%{_sourcedir}/$module-%{version}.pom" "$module/pom.xml"
    cp -p "%{_sourcedir}/$module.mf" "$module/bundle.mf"
    %pom_add_plugin :maven-jar-plugin "$module" '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
done
%mvn_package :asm-reactor __noinstall
# Already published Modulemaker, EasyMock and Byte Buddy RPMs require these two coordinates.
%mvn_compat_version org.ow2.asm:asm "" %{version} 9.10.1
%mvn_compat_version org.ow2.asm:asm-commons "" %{version} 9.10.1

%build
# The upstream test suites use the separate Gradle asm-test project.
%mvn_build -j -f -- -Dmaven.compiler.release=11 -Dproject.build.sourceEncoding=UTF-8
# Use ASM's release class-file pass and module descriptor generator.
install -d retrofitter
javac --release 11 -cp asm/target/classes -d retrofitter \
    tools/retrofitter/src/main/java/org/objectweb/asm/tools/Retrofitter.java
for module in asm asm-tree asm-analysis asm-commons asm-util; do
    java -cp retrofitter:asm/target/classes org.objectweb.asm.tools.Retrofitter \
        "$module/target/classes" %{version}
done

%install
%mvn_install
# The bootstrap XMvn saves its own copy of each JAR during the build.
# Apply the upstream class files and module descriptors to the installed JARs.
for module in asm asm-tree asm-analysis asm-commons asm-util; do
    jar --update --file "%{buildroot}%{_javadir}/%{name}/$module.jar" -C "$module/target/classes" .
done

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
