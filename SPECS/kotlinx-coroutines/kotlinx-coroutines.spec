# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           kotlinx-coroutines
Version:        1.10.2
Release:        %autorelease
Summary:        Kotlin coroutines and JVM reactive streams integration
License:        Apache-2.0
URL:            https://github.com/Kotlin/kotlinx.coroutines
VCS:            git:https://github.com/Kotlin/kotlinx.coroutines.git
#!RemoteAsset:  sha256:7479100ad1178d90bfbc4fa10837c64442a505ebee80c7a41d63134ef9323360
Source0:        https://codeload.github.com/Kotlin/kotlinx.coroutines/tar.gz/refs/tags/%{version}#/kotlinx.coroutines-%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:faf0c6538e53ddc0499a63664d8e763c216580b2e18e722ccbdf1b431a6afe26
Source2:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-coroutines-bom/%{version}/kotlinx-coroutines-bom-%{version}.pom
#!RemoteAsset:  sha256:658f576b96c832e7382406adb197d64d8e2e97de10e96dfa3700decfa2a60def
Source3:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-coroutines-core-jvm/%{version}/kotlinx-coroutines-core-jvm-%{version}.pom
#!RemoteAsset:  sha256:2bbd780a9ad4551b44318ef36b923d55bb3d64bbd34d9dffafb60c6fb84c940d
Source4:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-coroutines-reactive/%{version}/kotlinx-coroutines-reactive-%{version}.pom
#!RemoteAsset:  sha256:f241f0f67ba3a46d6ae3b697d1ab7fa5c689966c5fe3f0999c7d1fb3504e2e27
Source5:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlinx/kotlinx-coroutines-reactor/%{version}/kotlinx-coroutines-reactor-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(io.projectreactor:reactor-core)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlinx:atomicfu-jvm)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.reactivestreams:reactive-streams)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Kotlin coroutines implement structured concurrency, asynchronous streams
and cancellation. This package supplies the JVM core, Reactive Streams
and Project Reactor integrations.

%prep
%autosetup -n kotlinx.coroutines-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif
# Android lint annotations are unnecessary on the JVM. Rebuild the agent
# payload from its matching Kotlin source instead of using a class file.
sed -i '/^import android.annotation/d;/^@SuppressLint/d' \
    kotlinx-coroutines-core/jvm/src/debug/internal/AgentPremain.kt
rm kotlinx-coroutines-core/jvm/resources/DebugProbesKt.bin
# The untransformed JVM classes use the public AtomicFU library.
cp -p %{SOURCE3} core.pom
%pom_add_dep org.jetbrains.kotlinx:atomicfu-jvm core.pom

%build
base=$PWD
%if %{with bootstrap}
compiler=(java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
compiler+=(-no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.1)
classpath=$(xmvn-resolve -c org.jetbrains.kotlin:kotlin-stdlib org.jetbrains:annotations \
    org.jetbrains.kotlinx:atomicfu-jvm org.codehaus.mojo:animal-sniffer-annotations)
options=(
    -opt-in=kotlin.ExperimentalMultiplatform
    -opt-in=kotlinx.coroutines.InternalCoroutinesApi
    -opt-in=kotlinx.coroutines.ExperimentalCoroutinesApi
    -opt-in=kotlinx.coroutines.DelicateCoroutinesApi
    -opt-in=kotlinx.coroutines.ObsoleteCoroutinesApi
    -opt-in=kotlinx.coroutines.FlowPreview
    -opt-in=kotlin.contracts.ExperimentalContracts
    -opt-in=kotlin.experimental.ExperimentalTypeInference
    -opt-in=kotlinx.coroutines.ExperimentalForInheritanceCoroutinesApi
    -opt-in=kotlinx.coroutines.InternalForInheritanceCoroutinesApi
    -opt-in=kotlin.RequiresOptIn
)
pushd kotlinx-coroutines-core
find common/src concurrent/src jvm/src -name '*.kt' | sort > core.sources
sed -E 's|^([^/]+).*|-Xfragment-sources=\1:&|' core.sources > fragments
"${compiler[@]}" "${options[@]}" -module-name kotlinx-coroutines-core -Xmulti-platform \
    -Xfragments=common,concurrent,jvm -Xfragment-refines=concurrent:common,jvm:concurrent \
    @fragments -classpath "$classpath" @core.sources -d "$base/core"
popd
"${compiler[@]}" "${options[@]}" -Xallow-kotlin-package -classpath "$classpath:$base/core" \
    integration-testing/src/debugAgentTest/kotlin/DebugProbes.kt -d probes
cp probes/kotlin/coroutines/jvm/internal/DebugProbesKt.class core/DebugProbesKt.bin
cat > manifest <<'EOF'
Automatic-Module-Name: kotlinx.coroutines.core
Premain-Class: kotlinx.coroutines.debug.internal.AgentPremain
Can-Retransform-Classes: true
EOF
jar cfm core.jar manifest -C core . -C kotlinx-coroutines-core/jvm/resources .
classpath="$classpath:$base/core.jar:$(xmvn-resolve -c org.reactivestreams:reactive-streams io.projectreactor:reactor-core)"
for name in kotlinx-coroutines-reactive kotlinx-coroutines-reactor; do
    pushd reactive/"$name"
    find src -name '*.kt' | sort > jvm.sources
    "${compiler[@]}" "${options[@]}" -module-name "$name" -classpath "$classpath" @jvm.sources -d "$base/$name.jar"
    if test -d resources; then
        jar uf "$base/$name.jar" -C resources .
    fi
    classpath="$classpath:$base/$name.jar"
    popd
done
%mvn_artifact -Dtype=pom %{SOURCE2}
%mvn_artifact core.pom core.jar
%mvn_artifact %{SOURCE4} kotlinx-coroutines-reactive.jar
%mvn_artifact %{SOURCE5} kotlinx-coroutines-reactor.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
