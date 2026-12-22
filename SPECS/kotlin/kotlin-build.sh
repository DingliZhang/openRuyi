#!/bin/bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0
set -euo pipefail

base=$PWD
if [ -d kotlinc ]; then
    compiler=(java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
              org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
else
    compiler=(kotlinc)
fi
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
sed "$relocate" libraries/reflect/api/src/java9/java/module-info.java > module-info.java
javac --release 9 --module-path kotlin-stdlib.jar --patch-module kotlin.reflect=reflect-classes \
    -d reflect-classes/META-INF/versions/9 module-info.java
jar cfm kotlin-reflect.jar multi-release.mf -C reflect-classes .
