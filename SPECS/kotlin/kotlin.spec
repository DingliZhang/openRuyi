# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           kotlin
Version:        2.5.0
Release:        %autorelease
Summary:        Kotlin JVM libraries and command-line compiler
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://kotlinlang.org/
VCS:            git:https://github.com/JetBrains/kotlin.git
# Use the upstream v2.5.0 commit to generate the release archive.
#!RemoteAsset:  git+https://github.com/JetBrains/kotlin.git#9e595e8c8769c928d75875e38cf9daa27f10105e
#!CreateArchive
Source0:        %{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:2667b7cda4a6bc8a09e5463adf3b5984e08d94e72338277affa8594d8b6e5cd1
Source1:        https://codeload.github.com/protocolbuffers/protobuf/tar.gz/refs/tags/v2.6.1#/protobuf-2.6.1.tar.gz
%if %{with bootstrap}
# Use the release compiler to bootstrap the JVM compiler from source.
# Only the private runtime dependencies identified below are retained.
#!RemoteAsset:  sha256:eed3e0c994d7588d27f74e80c5623a97118006d78ed2c5bb756af97903815a27
Source2:        https://github.com/JetBrains/kotlin/releases/download/v%{version}/kotlin-compiler-%{version}.zip
%endif
#!RemoteAsset:  sha256:9fff541cda102f01692c48027406f27bf5429db79e725816c4b42fdeae8b8701
Source3:        https://codeload.github.com/Kotlin/kotlinx.collections.immutable/tar.gz/refs/tags/v0.5.1#/kotlinx.collections.immutable-0.5.1.tar.gz
#!RemoteAsset:  sha256:973b92508b62cc1571f5aad582a8e1c0702b7fc327ff06c40ba488e0272cb292
Source4:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlin/kotlin-stdlib/%{version}/kotlin-stdlib-%{version}.pom
#!RemoteAsset:  sha256:982e26f403f0afc31eb0cf0bf52143bc2c8fb0f3eac92550db278f5ad53320c6
Source5:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlin/kotlin-stdlib-jdk7/%{version}/kotlin-stdlib-jdk7-%{version}.pom
#!RemoteAsset:  sha256:782a06fa7644a881bf09c5bd3270582dfdfae0dde5a703529411cdca53803271
Source6:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlin/kotlin-stdlib-jdk8/%{version}/kotlin-stdlib-jdk8-%{version}.pom
#!RemoteAsset:  sha256:8a7b227a9cf2d749131548d3e575daad9483c7945057df382d3398db2ba19441
Source7:        https://maven.aliyun.com/repository/central/org/jetbrains/kotlin/kotlin-reflect/%{version}/kotlin-reflect-%{version}.pom
#!RemoteAsset:  sha256:284b8942a97ac6dda9846194cf7b62050e5664f748c1404e8b64dddee5194b6b
Source8:        https://codeload.github.com/amaembo/streamex/tar.gz/refs/tags/streamex-0.9.0#/streamex-0.9.0.tar.gz
Patch0:         2000-kotlin-jvm-compiler.patch

BuildArch:      noarch
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(ch.qos.reload4j:reload4j)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(io.vavr:vavr)
BuildRequires:  mvn(it.unimi.dsi:fastutil)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.fusesource.jansi:jansi)
BuildRequires:  mvn(org.jetbrains:annotations)
BuildRequires:  mvn(org.jspecify:jspecify)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)
%if %{without bootstrap}
BuildRequires:  kotlin-compiler
%endif

%description
Kotlin provides standard collections, ranges, type conversions and
runtime reflection for Kotlin applications on the Java virtual machine.

%package compiler
Summary:        Kotlin command-line compiler for the Java virtual machine
Requires:       %{name} = %{version}-%{release}
Requires:       java-devel
Requires:       mvn(ch.qos.reload4j:reload4j)
Requires:       mvn(com.google.code.findbugs:jsr305)
Requires:       mvn(com.google.code.gson:gson)
Requires:       mvn(com.google.guava:failureaccess)
Requires:       mvn(com.google.guava:guava)
Requires:       mvn(io.vavr:vavr)
Requires:       mvn(it.unimi.dsi:fastutil)
Requires:       mvn(javax.inject:javax.inject)
Requires:       mvn(org.fusesource.jansi:jansi)
Requires:       mvn(org.jetbrains:annotations)
Requires:       mvn(org.ow2.asm:asm)
Requires:       mvn(org.ow2.asm:asm-analysis)
Requires:       mvn(org.ow2.asm:asm-commons)
Requires:       mvn(org.ow2.asm:asm-tree)
Requires:       mvn(org.ow2.asm:asm-util)
Provides:       bundled(intellij-core) = 261.24374.151
Provides:       bundled(kotlinx-collections-immutable) = 0.5.1
Provides:       bundled(kotlinx-coroutines-core-jvm) = 1.8.0
Provides:       bundled(opentelemetry-api) = 1.41.0
Provides:       bundled(streamex) = 0.9.0

%description compiler
The kotlinc command compiles Kotlin sources to JVM class files or JARs.
Its parser and bootstrap libraries are private to the compiler.

%prep
%autosetup -p1 -a 1
tar -xf %{SOURCE3}
tar -xf %{SOURCE8}
%if %{with bootstrap}
unzip -q %{SOURCE2} 'kotlinc/lib/*'
%endif
# This is the version field generated by prepare/build.version.
sed -i 's/KotlinVersion(2, 5, 255)/KotlinVersion(2, 5, 0)/' libraries/stdlib/src/kotlin/util/KotlinVersion.kt
cp -p %{SOURCE7} kotlin-reflect.pom
%pom_add_dep javax.inject:javax.inject kotlin-reflect.pom

%build
set -eu -o pipefail
base=$PWD
%if %{with bootstrap}
compiler=(java -Xmx11g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc -J-Xmx11g -J-XX:ActiveProcessorCount=4 -J-Dkotlin.build.compiler=true)
%endif
annotations=$(xmvn-resolve org.jetbrains:annotations)
inject=$(xmvn-resolve javax.inject:javax.inject)

# Compile the common and JVM source sets at once, including the JDK 7
# and JDK 8 implementations merged into the standard library since 1.8.
pushd libraries/stdlib
mkdir -p target/classes
find common/src src unsigned/src -name '*.kt' | sort > common.sources
find jvm/src jvm/builtins jvm/runtime jdk7/src jdk8/src \
    \( -name '*.kt' -o -name '*.java' \) | sort > platform.sources
common=$(paste -sd, common.sources)
"${compiler[@]}" -module-name kotlin-stdlib -Xjdk-release=8 -jvm-default=disable \
    -Xallow-kotlin-package -Xexpect-actual-classes -Xmultifile-parts-inherit \
    -Xuse-14-inline-classes-mangling-scheme -Xno-new-java-annotation-targets \
    -Xoutput-builtins-metadata \
    -opt-in=kotlin.contracts.ExperimentalContracts -opt-in=kotlin.ExperimentalMultiplatform \
    -Xstdlib-compilation -Xcompanion-blocks -Xcollection-literals -Xdont-warn-on-error-suppression \
    -Xreturn-value-checker=full -Xmulti-platform "-Xcommon-sources=$common" \
    -no-stdlib -no-reflect -cp "$annotations" -d target/classes @common.sources @platform.sources
grep '\.java$' platform.sources > java.sources
javac --release 8 -cp "target/classes:$annotations" -d target/classes @java.sources
javac --release 9 --patch-module kotlin.stdlib=target/classes \
    -d target/classes/META-INF/versions/9 jvm/java9/module-info.java
printf 'Multi-Release: true\n' > "$base/multi-release.mf"
jar cfm "$base/kotlin-stdlib.jar" "$base/multi-release.mf" -C target/classes .
for jdk in jdk7 jdk8; do
    javac --release 9 --module-path "$base" -d "target/$jdk/META-INF/versions/9" "$jdk/java9/module-info.java"
    jar cfm "$base/kotlin-stdlib-$jdk.jar" "$base/multi-release.mf" -C "target/$jdk" .
done
popd

# Kotlin patches CodedInputStream and embeds a relocated lite runtime.
# Select the same Java files as dependencies/protobuf/protobuf-lite.
mkdir -p reflect-classes proto
javac --release 8 -d reflect-classes libraries/tools/kotlin-annotations-jvm/src/kotlin/annotations/jvm/*.java
sed -n '/<id>lite<\/id>/,/<\/includes>/s@^ *<include>\*\*/\(.*\.java\)</include>.*@\1@p' \
    protobuf-*/java/pom.xml > lite.list
while read -r file; do
    if [ "$file" = CodedInputStream.java ]; then
        src=dependencies/protobuf/protobuf-patches/src/main/java/com/google/protobuf
    else
        src=$(echo protobuf-*/java/src/main/java/com/google/protobuf)
    fi
    sed 's/com\.google\.protobuf/kotlin.reflect.jvm.internal.impl.protobuf/g' "$src/$file" > "proto/$file"
done < lite.list
javac --release 8 -d reflect-classes proto/*.java

# Match the embedded modules and relocated package names in libraries/reflect.
parts=(core/{names,language.model,language.targets,metadata,metadata.jvm,compiler.common,compiler.common.jvm,deserialization.common}
       core/{deserialization.common.jvm,descriptors,descriptors.jvm,deserialization}
       core/{descriptors.runtime,reflection.common.jvm,util.runtime,reflection.jvm} libraries/kotlinx-metadata{,/jvm})
for part in "${parts[@]}"; do
    find "$part/src" \( -name '*.kt' -o -name '*.java' \)
done | sort > reflect.list
relocate='s/org\.jetbrains\.kotlin/kotlin.reflect.jvm.internal.impl/g;s/kotlin\.metadata/kotlin.reflect.jvm.internal.impl.km/g'
# Keep the compiler's copy of these sources in the original namespace.
mkdir -p reflect-src
xargs -d '\n' cp --parents -t reflect-src < reflect.list
sed -i 's|^|reflect-src/|' reflect.list
xargs -d '\n' sed -i "$relocate" < reflect.list
classpath="reflect-classes:$base/kotlin-stdlib.jar:$annotations:$inject"
"${compiler[@]}" -module-name kotlin-reflection -Xcontext-sensitive-resolution -Xjdk-release=8 \
    -opt-in=kotlin.ExperimentalContextParameters -opt-in=kotlin.reflect.jvm.internal.impl.K1Deprecation \
    -Xallow-kotlin-package -Xno-new-java-annotation-targets \
    -Xdont-warn-on-error-suppression -no-stdlib -no-reflect -cp "$classpath" \
    -d reflect-classes @reflect.list
grep '\.java$' reflect.list > reflect-java.list
javac --release 8 -cp "$classpath" -d reflect-classes @reflect-java.list
for part in "${parts[@]}"; do
    if [ -d "$part/resources" ]; then
        cp -a "$part/resources/." reflect-classes/
    fi
done
for service in reflect-classes/META-INF/services/*; do
    sed "$relocate" "$service" > "$(echo "$service" | sed "$relocate")"
    rm "$service"
done
sed "$relocate" libraries/reflect/api/src/java9/java/module-info.java > reflect-src/module-info.java
javac --release 9 --module-path kotlin-stdlib.jar --patch-module kotlin.reflect=reflect-classes \
    -d reflect-classes/META-INF/versions/9 reflect-src/module-info.java
jar cfm kotlin-reflect.jar multi-release.mf -C reflect-classes .

# Reuse the lite sources above with the compiler's protobuf namespace.
mkdir -p compiler-classes
sed -i 's/kotlin\.reflect\.jvm\.internal\.impl\.protobuf/org.jetbrains.kotlin.protobuf/g' proto/*.java
javac --release 8 -d compiler-classes proto/*.java \
    libraries/tools/kotlin-annotations-jvm/src/kotlin/annotations/jvm/*.java

# Build the JVM compiler's embedded support libraries from their tagged sources.
pushd kotlinx.collections.immutable-*/core
find commonMain/src -name '*.kt' | sort > common.sources
find jvmMain/src -name '*.kt' | sort > jvm.sources
"${compiler[@]}" -module-name kotlinx-collections-immutable -jvm-target 1.8 \
    -no-reflect -no-stdlib -cp "$base/kotlin-stdlib.jar" \
    -Xmulti-platform -Xcommon-sources="$(paste -sd, common.sources)" -opt-in=kotlin.RequiresOptIn \
    @common.sources @jvm.sources -d "$base/kotlinx-collections-immutable.jar"
popd
find streamex-streamex-*/src/main/java -name '*.java' | sort > streamex.list
javac --release 8 -cp "$(xmvn-resolve org.jspecify:jspecify)" -d streamex-classes @streamex.list
jar cf streamex.jar -C streamex-classes .
"${compiler[@]}" -module-name kotlin-script-runtime -jvm-target 1.8 -Xallow-kotlin-package \
    -no-stdlib -no-reflect -cp kotlin-stdlib.jar -d kotlin-script-runtime.jar core/script.runtime/src

# All Maven dependencies on the private CLI class path are system JARs.
deps=(
    ch.qos.reload4j:reload4j com.google.code.findbugs:jsr305 com.google.code.gson:gson
    com.google.guava:failureaccess com.google.guava:guava io.vavr:vavr
    it.unimi.dsi:fastutil javax.inject:javax.inject org.fusesource.jansi:jansi
    org.jetbrains:annotations org.ow2.asm:asm org.ow2.asm:asm-analysis
    org.ow2.asm:asm-commons org.ow2.asm:asm-tree org.ow2.asm:asm-util
)
mkdir -p cli/lib
resolved=$(xmvn-resolve -c "${deps[@]}")
IFS=: read -ra jars <<< "$resolved"
test "${#jars[@]}" -eq "${#deps[@]}"
for jar in "${jars[@]}"; do
    test -s "$jar"
    ln -s "$(realpath -ms --relative-to=%{_datadir}/kotlin/lib "$jar")" cli/lib/
done
mv cli/lib/annotations.jar cli/lib/annotations-13.0.jar
%if %{with bootstrap}
# Use the IntelliJ parser bundled by JetBrains until it is packaged separately.
# OpenTelemetry and coroutines depend on JUnit which needs kotlinc first.
# Extract only the private runtime. Never include upstream Kotlin compiler classes.
mkdir idea-classes
unzip -q kotlinc/lib/kotlin-compiler.jar -d idea-classes \
    'com/intellij/*' 'io/opentelemetry/*' 'org/jetbrains/concurrency/*' 'org/picocontainer/*' \
    'META-INF/intellij.*' 'META-INF/services/com.intellij.*' 'messages/*' \
    -x 'com/intellij/openapi/fileTypes/BinaryFileTypeDecompilers.class'
# IntelliJ references a relocated ASM. Retarget it to the system ASM.
cat > Unshade.java <<'JAVA'
import java.nio.file.*;
import org.objectweb.asm.*;
import org.objectweb.asm.commons.*;

class Unshade {
    public static void main(String[] args) throws Exception {
        var remapper = new Remapper(Opcodes.ASM9) {
            public String map(String name) {
                return name.startsWith("org/jetbrains/org/objectweb/asm/") ? name.substring("org/jetbrains/".length()) : name;
            }
        };
        for (String arg : args) {
            var file = Path.of(arg);
            var writer = new ClassWriter(0);
            new ClassReader(Files.readAllBytes(file)).accept(new ClassRemapper(writer, remapper), 0);
            Files.write(file, writer.toByteArray());
        }
    }
}
JAVA
grep -ralZ --include='*.class' 'org/jetbrains/org/objectweb/asm/' idea-classes/com/intellij |
    xargs -0 java -cp "$resolved" Unshade.java
jar cf idea-core.jar -C idea-classes .
cp -p kotlinc/lib/kotlinx-coroutines-core-jvm.jar .
%else
cp -p %{_datadir}/kotlin/lib/{idea-core,kotlinx-coroutines-core-jvm}.jar .
%endif

# JVM CLI modules from repo/kotlin-build-helpers/src/CompilerModules.kt.
# Include the shared FIR, metadata and IR models used by the JVM backend.
parts=(
    build-common
    compiler/{arguments.common,backend,backend.common.jvm,cli,compiler.version,config,config.jvm,container}
    compiler/build-tools/{kotlin-build-statistics,kotlin-build-tools-api,kotlin-build-tools-jdk-utils}
    compiler/cli/{cli-base,cli-jvm,cli-metadata}
    compiler/fir/{checkers,cones,diagnostic-renderers,entrypoint,fir-deserialization,fir-jvm,fir-native}
    compiler/fir/{fir-serialization,fir2ir,fir2ir/jvm-backend,plugin-utils,providers,resolve,semantics,tree}
    compiler/fir/checkers/checkers.{js,jvm,native,wasm,web.common}
    compiler/fir/raw-fir/{light-tree2fir,mp-parsing2fir,psi2fir,raw-fir.common}
    compiler/{frontend,frontend.common,frontend.common-psi,frontend.common.jvm,frontend.java,frontend/cfg}
    compiler/{incremental-compilation-impl,java-direct,multiplatform-parsing/common,plugin-api}
    compiler/ir/{backend.common,backend.jvm,backend.jvm/codegen,backend.jvm/entrypoint,backend.jvm/lower}
    compiler/ir/ir.{actualization,inline,objcinterop,psi2ir,tree,validation}
    compiler/ir/serialization.{common,jvm}
    compiler/psi/{parser,psi-api,psi-frontend-utils,psi-impl,psi-utils}
    compiler/{resolution,resolution.common,resolution.common.js,resolution.common.jvm,serialization,serialization.common}
    compiler/{util,util-io,util-klib,util-klib-abi,util-klib-metadata}
    core/compiler.common{,.js,.jvm,.native,.wasm,.web}
    core/{descriptors,descriptors.jvm,descriptors.runtime,deserialization,deserialization.common,deserialization.common.jvm}
    core/{language.model,language.targets,language.targets.jvm,language.version-settings}
    core/{metadata,metadata.jvm,names,reflection.common.jvm,util.runtime}
    js/{js.ast,js.config} libraries/tools/kotlin-tooling-core
    native/{base,binary-options,frontend,native.config,utils} wasm/{wasm.config,wasm.frontend}
)
# Skip Gradle incremental runners, platform-only lowering and a duplicate adapter.
for part in "${parts[@]}"; do
    for dir in "$part"/{src,gen}; do
        [ -d "$dir" ] || continue
        if [ -d "$dir/main" ]; then dir="$dir/main"; fi
        find "$dir" \( -name '*.kt' -o -name '*.java' \) \
            ! -name module-info.java ! -name 'Incremental?*CompilerRunner*.kt' \
            ! -name NativeFirstPhaseLoweringPhases.kt \
            ! -path 'compiler/frontend.common.jvm/src/org/jetbrains/kotlin/util/vavr/*'
    done
done | LC_ALL=C sort -u > compiler.list

# The joint module uses JVM default methods directly.
sed -i 's/AnnotationDescriptor.DefaultImpls.getFqName(this)/AnnotationDescriptor.super.getFqName()/' \
    core/descriptors/src/org/jetbrains/kotlin/descriptors/annotations/AnnotationDescriptorImpl.java

# Use upstream ASM API names and IntelliJ's inlined file extension constants.
xargs -d '\n' sed -i \
    -e 's/org\.jetbrains\.org\.objectweb\.asm/org.objectweb.asm/g' \
    -e 's/Opcodes\.API_VERSION/Opcodes.ASM9/g' \
    -e 's/JavaFileType\.DEFAULT_EXTENSION/"java"/g' \
    -e 's/JavaFileType\.DOT_DEFAULT_EXTENSION/".java"/g' \
    -e 's/JavaClassFileType\.DEFAULT_EXTENSION/"class"/g' < compiler.list
grep -E '^compiler/backend/|/FileBasedKotlinClass\.java$' compiler.list |
    xargs -d '\n' sed -i 's/\bAPI_VERSION\b/ASM9/g'
cp="compiler-classes:kotlin-stdlib.jar:kotlin-reflect.jar:idea-core.jar:kotlinx-coroutines-core-jvm.jar"
cp="$cp:kotlinx-collections-immutable.jar:streamex.jar:$resolved"
"${compiler[@]}" -module-name kotlin-compiler -jvm-target 1.8 -jvm-default=no-compatibility \
    -no-stdlib -no-reflect -cp "$cp" -Xallow-kotlin-package -Xmulti-platform \
    -Xcontext-sensitive-resolution -Xname-based-destructuring=complete -Xcollection-literals \
    -Xexplicit-context-arguments -Xjspecify-annotations=ignore \
    -opt-in=kotlin.RequiresOptIn -opt-in=org.jetbrains.kotlin.K1Deprecation \
    -opt-in=org.jetbrains.kotlin.compiler.plugin.ExperimentalCompilerApi \
    -opt-in=org.jetbrains.kotlin.ir.symbols.UnsafeDuringIrConstructionAPI \
    -opt-in=org.jetbrains.kotlin.fir.symbols.SymbolInternals \
    -opt-in=org.jetbrains.kotlin.psi.KtImplementationDetail \
    -opt-in=org.jetbrains.kotlin.psi.KtIdeApi -opt-in=org.jetbrains.kotlin.psi.KtExperimentalApi \
    -opt-in=org.jetbrains.kotlin.fir.declarations.DirectDeclarationsAccess \
    -opt-in=org.jetbrains.kotlin.ir.ObsoleteDescriptorBasedAPI \
    -opt-in=org.jetbrains.kotlin.fir.scopes.ScopeFunctionRequiresPrewarm \
    -opt-in=org.jetbrains.kotlin.backend.konan.InternalKotlinNativeApi \
    -opt-in=org.jetbrains.kotlin.utils.addToStdlib.UnsafeCastFunction \
    -opt-in=org.jetbrains.kotlin.types.model.K2Only -nowarn -d compiler-classes @compiler.list
grep '\.java$' compiler.list > compiler-java.list
javac -proc:none --release 17 -cp "$cp" -d compiler-classes @compiler-java.list

for resources in compiler/cli/{,cli-base/}resources core/{descriptors.jvm,deserialization}/resources; do
    cp -a "$resources/." compiler-classes/
done
echo '%{version}' > compiler-classes/META-INF/compiler.version
unzip -q kotlin-stdlib.jar '*.kotlin_builtins' -d compiler-classes
for jar in kotlin-stdlib{,-jdk7,-jdk8}.jar kotlin-reflect.jar; do
    ln -s "../../java/kotlin/$jar" cli/lib/
done
cp -p {kotlin-script-runtime,kotlinx-collections-immutable,streamex,idea-core,kotlinx-coroutines-core-jvm}.jar cli/lib/
(
    cd cli/lib
    echo 'Manifest-Version: 1.0'
    echo 'Main-Class: org.jetbrains.kotlin.cli.jvm.K2JVMCompiler'
    echo "Class-Path: $(echo *.jar)"
) > compiler.mf
jar cfm cli/lib/kotlin-compiler.jar compiler.mf -C compiler-classes .

# Load the parser and its compiler extensions with the same class loader.
install -Dpm 0755 compiler/cli/bin/kotlinc cli/bin/kotlinc
sed -i '1c#!/bin/bash' cli/bin/kotlinc
sed -i 's|"\${KOTLIN_HOME}/lib/kotlin-preloader.jar" "org.jetbrains.kotlin.preloading.Preloader" "-cp" ||' cli/bin/kotlinc

%mvn_artifact %{SOURCE4} kotlin-stdlib.jar
%mvn_artifact %{SOURCE5} kotlin-stdlib-jdk7.jar
%mvn_artifact %{SOURCE6} kotlin-stdlib-jdk8.jar
%mvn_artifact kotlin-reflect.pom kotlin-reflect.jar

%install
%mvn_install
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_datadir}/kotlin
cp -a cli/{bin,lib} %{buildroot}%{_datadir}/kotlin/
ln -s ../share/kotlin/bin/kotlinc %{buildroot}%{_bindir}/kotlinc
install -pm 0644 kotlinx.collections.immutable-*/LICENSE.txt immutable-LICENSE.txt
install -pm 0644 streamex-streamex-*/LICENSE streamex-LICENSE.txt

%files -f .mfiles
%doc ReadMe.md
%license license/LICENSE.txt license/NOTICE.txt license/COPYRIGHT.txt license/third_party/protobuf_license.txt

%files compiler
%license license/LICENSE.txt license/NOTICE.txt license/COPYRIGHT.txt
%license license/third_party/{opentelemetry_license,protobuf_license}.txt
%license immutable-LICENSE.txt streamex-LICENSE.txt
%{_bindir}/kotlinc
%{_datadir}/kotlin

%changelog
%autochangelog
