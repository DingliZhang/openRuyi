# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.5.0

Name:           kotlinpoet
Version:        2.5.0
Release:        %autorelease
Summary:        Kotlin source generation API
License:        Apache-2.0
URL:            https://github.com/square/kotlinpoet
VCS:            git:https://github.com/square/kotlinpoet.git
#!RemoteAsset:  sha256:258f79ebd4cafb0834cf1ebb3f3402bb5aaefc4ab095d20fae72042944a3e343
Source0:        https://codeload.github.com/square/kotlinpoet/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:eed3e0c994d7588d27f74e80c5623a97118006d78ed2c5bb756af97903815a27
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:53f34a4ba7b9c4893ba71c02aa1c1014e07fd6709ebe093b214f1698c6ac9792
Source2:        https://maven.aliyun.com/repository/central/com/squareup/kotlinpoet-jvm/%{version}/kotlinpoet-jvm-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-reflect)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
KotlinPoet creates Kotlin source files from programmatic descriptions of
classes, functions and expressions.

%prep
%autosetup -n kotlinpoet-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif

%build
base=$PWD
%if %{with bootstrap}
compiler=(java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
compiler+=(-no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.2 -jvm-default=no-compatibility)
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains.kotlin:kotlin-reflect org.jetbrains:annotations)
pushd kotlinpoet
find src/commonMain/kotlin -name '*.kt' | sort > common.sources
find src/jvmMain/kotlin -name '*.kt' | sort > jvm.sources
"${compiler[@]}" -module-name kotlinpoet -Xmulti-platform -Xexpect-actual-classes \
    -opt-in=com.squareup.kotlinpoet.DelicateKotlinPoetApi \
    -Xcommon-sources="$(paste -sd, common.sources)" -classpath "$classpath" \
    @common.sources @jvm.sources -d "$base/kotlinpoet-jvm.jar"
popd
%mvn_artifact %{SOURCE2} kotlinpoet-jvm.jar
%mvn_alias com.squareup:kotlinpoet-jvm com.squareup:kotlinpoet

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
