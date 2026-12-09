# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1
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
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  xmvn
%endif

%description
Java bytecode manipulation framework.

%prep
%autosetup -n asm-ASM_%{tagver}

%build
modules=(asm asm-tree asm-analysis asm-commons asm-util)
poms=(%{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5})
classpath=.

for index in "${!modules[@]}"; do
    module="${modules[$index]}"
    mkdir -p "$module/classes"
    find "$module/src/main/java" -name '*.java' > "$module/sources"
    javac --release 11 -cp "$classpath" -d "$module/classes" @"$module/sources"
    jar --create --file "$module.jar" -C "$module/classes" .
    cp "${poms[$index]}" "$module.pom"
    %pom_remove_parent "$module.pom"
    %{?jpb_env} %mvn_artifact "$module.pom" "$module.jar"
    classpath="$classpath:$module.jar"
done

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt
%changelog
%autochangelog
