# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           kotlinx-atomicfu
Version:        0.27.0
Release:        %autorelease
Summary:        Atomic operations for Kotlin on the JVM
License:        Apache-2.0
URL:            https://github.com/Kotlin/kotlinx-atomicfu
VCS:            git:https://github.com/Kotlin/kotlinx-atomicfu.git
#!RemoteAsset:  sha256:2273c6ad0eb2a7f281799b1e48d30c6b4adf8a83cb85a4d2fc76d6b2d97f603a
Source0:        https://codeload.github.com/Kotlin/kotlinx-atomicfu/tar.gz/refs/tags/%{version}#/kotlinx-atomicfu-%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:5b253355ccc06f251cb852ae0472a42d5fbd4d029959e6d7823e9d139ea03d99
Source2:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/atomicfu-jvm/%{version}/atomicfu-jvm-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
AtomicFU supplies the JVM implementations of Kotlin atomic primitives
and locking operations used by concurrent libraries.

%prep
%autosetup -n kotlinx-atomicfu-%{version}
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
compiler+=(-no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.1)
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains:annotations)
pushd atomicfu
find src/commonMain/kotlin -name '*.kt' | sort > common.sources
find src/jvmMain/kotlin -name '*.kt' | sort > jvm.sources
"${compiler[@]}" -module-name atomicfu -Xmulti-platform -Xcommon-sources="$(paste -sd, common.sources)" \
    -classpath "$classpath" @common.sources @jvm.sources -d "$base/atomicfu-jvm.jar"
popd
%mvn_artifact %{SOURCE2} atomicfu-jvm.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
