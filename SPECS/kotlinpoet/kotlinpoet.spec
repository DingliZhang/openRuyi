# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kotlinpoet
Version:        2.5.0
Release:        %autorelease
Summary:        Kotlin source generation API
License:        Apache-2.0
URL:            https://github.com/square/kotlinpoet
VCS:            git:https://github.com/square/kotlinpoet.git
#!RemoteAsset:  sha256:258f79ebd4cafb0834cf1ebb3f3402bb5aaefc4ab095d20fae72042944a3e343
Source0:        https://codeload.github.com/square/kotlinpoet/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:53f34a4ba7b9c4893ba71c02aa1c1014e07fd6709ebe093b214f1698c6ac9792
Source1:        https://maven.aliyun.com/repository/central/com/squareup/kotlinpoet-jvm/%{version}/kotlinpoet-jvm-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  kotlin-compiler
BuildRequires:  maven-local
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains:annotations)

%description
KotlinPoet creates Kotlin source files from programmatic descriptions of
classes, functions and expressions.

%prep
%autosetup -n kotlinpoet-%{version}

%build
base=$PWD
compiler=(kotlinc -J-Xmx3g -J-XX:ActiveProcessorCount=4
          -no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.2 -jvm-default=no-compatibility)
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains.kotlin:kotlin-reflect org.jetbrains:annotations)
pushd kotlinpoet
find src/commonMain/kotlin -name '*.kt' | sort > common.sources
find src/jvmMain/kotlin -name '*.kt' | sort > jvm.sources
"${compiler[@]}" -module-name kotlinpoet -Xmulti-platform -Xexpect-actual-classes \
    -opt-in=com.squareup.kotlinpoet.DelicateKotlinPoetApi \
    -Xcommon-sources="$(paste -sd, common.sources)" -classpath "$classpath" \
    @common.sources @jvm.sources -d "$base/kotlinpoet-jvm.jar"
popd
%mvn_artifact %{SOURCE1} kotlinpoet-jvm.jar
%mvn_alias com.squareup:kotlinpoet-jvm com.squareup:kotlinpoet

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
