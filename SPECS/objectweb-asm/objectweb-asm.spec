# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Upstream uses underscores in release tags.
%global tagver 9_9_1

Name:           objectweb-asm
Version:        9.9.1
Release:        %autorelease
Summary:        Java bytecode manipulation framework
License:        BSD-3-Clause
URL:            https://asm.ow2.io/
#!RemoteAsset:  sha256:8cd806938681afa5de1f387798f9708bc836fc42c4c4948317deea6047bb599f
Source0:        https://gitlab.ow2.org/asm/asm/-/archive/ASM_%{tagver}/asm-ASM_%{tagver}.tar.gz
#!RemoteAsset:  sha256:aca68dee9ba2f6cd90ffde728efdc7e3ebfcf59f3f41fbfe248d2d01d5b866af
Source1:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm/%{version}/asm-%{version}.pom
#!RemoteAsset:  sha256:67fee446ba512871300738f0f956f61a500a852f6861ff70f0a3c7bf0c0fa405
Source2:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-tree/%{version}/asm-tree-%{version}.pom
#!RemoteAsset:  sha256:36217e82d8a60134cf210f80eb76ddae595591c6085cab816b5aa10ce99fcba0
Source3:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-analysis/%{version}/asm-analysis-%{version}.pom
#!RemoteAsset:  sha256:def70fa7d3a4bb71660bc661523329579a4bc31ccc96c42d3a5c3b9f76a6b649
Source4:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-commons/%{version}/asm-commons-%{version}.pom
#!RemoteAsset:  sha256:527969d08a4d75f9bdaf9cbf3837e98696a29890bc017d95fca6ff810f0d704c
Source5:        https://maven.aliyun.com/repository/central/org/ow2/asm/asm-util/%{version}/asm-util-%{version}.pom
Source6:        reactor-pom.xml
BuildArch:      noarch
BuildSystem:    maven

# Upstream tests use the asm-test fixtures and the Jupiter Platform provider.
BuildOption(build):  -j -f
BuildOption(build):  -- -Dmaven.compiler.release=11 -Dproject.build.sourceEncoding=UTF-8
BuildRequires:  maven-local

%description
Java bytecode manipulation framework.

%prep
%autosetup -n asm-ASM_%{tagver}
install -pm 0644 %{SOURCE6} pom.xml
install -pm 0644 %{SOURCE1} asm/pom.xml
install -pm 0644 %{SOURCE2} asm-tree/pom.xml
install -pm 0644 %{SOURCE3} asm-analysis/pom.xml
install -pm 0644 %{SOURCE4} asm-commons/pom.xml
install -pm 0644 %{SOURCE5} asm-util/pom.xml

for module in asm asm-tree asm-analysis asm-commons asm-util; do
    # The OW2 parent only supplies the original publishing configuration.
    %pom_remove_parent "$module"
    install -Dpm 0644 LICENSE.txt "$module/src/main/resources/META-INF/LICENSE.txt"
done

%mvn_package :asm-reactor __noinstall

%build -a
# Restore the module descriptors and compatibility transformation that the
# upstream Gradle build applies with its Retrofitter.
retrofitter=tools/retrofitter/src/main
asm_jar="asm/target/asm-%{version}.jar"
javac --release 11 -cp "$asm_jar" -d retrofit-classes \
    "$retrofitter/java/org/objectweb/asm/tools/Retrofitter.java"
for module in asm asm-tree asm-analysis asm-commons asm-util; do
    java -cp "$asm_jar:retrofit-classes:$retrofitter/resources" \
        org.objectweb.asm.tools.Retrofitter "$module/target/classes" %{version}
    jar --update --file "$module/target/$module-%{version}.jar" \
        -C "$module/target/classes" .
done

%check
jar --describe-module --file asm/target/asm-%{version}.jar \
    | grep -F 'org.objectweb.asm@%{version}'
jar --describe-module --file asm-util/target/asm-util-%{version}.jar \
    | grep -F 'requires org.objectweb.asm'

%files -f .mfiles
%license LICENSE.txt
%changelog
%autochangelog
