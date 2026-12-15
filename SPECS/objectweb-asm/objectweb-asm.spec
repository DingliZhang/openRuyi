# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Required by the initial Maven toolchain.
%bcond bootstrap 1

%global tagver 9_10_1

Name:           objectweb-asm
Version:        9.10.1
Release:        %autorelease
Summary:        Java bytecode manipulation framework
License:        BSD-3-Clause
URL:            https://asm.ow2.io/
VCS:            git:https://gitlab.ow2.org/asm/asm.git
#!RemoteAsset:  sha256:ef72ea058b91514b750165591d7245c23bc3c60e11e14933f23a0cc4bc69b08c
Source0:        https://gitlab.ow2.org/asm/asm/-/archive/ASM_%{tagver}/asm-ASM_%{tagver}.tar.gz
#!RemoteAsset:  sha256:e1b1c3832ca3ac0a9e563c405f4c760118b5556a4920daee14058886197e094d
Source1:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm/%{version}/asm-%{version}.pom
#!RemoteAsset:  sha256:963eebdea6e2e1ff25c9068b64a238e1585c99f8acd455595ac159a7f52b6c41
Source2:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-tree/%{version}/asm-tree-%{version}.pom
#!RemoteAsset:  sha256:534fbb85f643c2330691e92652ec40dd497b4f279ef13d829d85858905d33ba3
Source3:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-analysis/%{version}/asm-analysis-%{version}.pom
#!RemoteAsset:  sha256:ceb2c43f3a273db88af8652d89ed6312f3e91a1a1e0ffc6f7823169278cf795c
Source4:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-commons/%{version}/asm-commons-%{version}.pom
#!RemoteAsset:  sha256:fcea2bad7868ed18949a2e71c40cf26de1516d16440e63f585c3e05d285c0d2b
Source5:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-util/%{version}/asm-util-%{version}.pom
Source6:        asm.mf
Source7:        asm-tree.mf
Source8:        asm-analysis.mf
Source9:        asm-commons.mf
Source10:       asm-util.mf
Source11:       reactor-pom.xml
#!RemoteAsset:  sha256:709472d69cf785d4b679eee0e6e0575d4b104476ddf35265ef1117e73c129cd4
Source12:       https://maven.aliyun.com/repository/central/org/ow2/asm/asm-bom/%{version}/asm-bom-%{version}.pom
BuildArch:      noarch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
%endif
BuildRequires:  mvn(org.ow2:ow2:pom:)
Requires:       mvn(org.ow2:ow2:pom:)
Obsoletes:      objectweb-asm-9.10 < 9.11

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
%mvn_compat_version org.ow2.asm:asm "" %{version}
%mvn_compat_version org.ow2.asm:asm-commons "" %{version}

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
