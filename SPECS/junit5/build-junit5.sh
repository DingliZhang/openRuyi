#!/usr/bin/bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

set -euo pipefail

jupiter_version=$1
platform_version=$2
kotlin_home=$3
jre_generator=$4
junit_jar=$5
hamcrest_jar=$6
work=$PWD/build-rpm

mkdir -p "$work"/{jars,model}
"$kotlin_home/bin/kotlinc" -Xjdk-release=17 \
    -d "$work/model" gradle/base/code-generator-model/src/main/kotlin
java -cp "$work/model:$work/build-deps/*:$kotlin_home/lib/kotlin-stdlib.jar" \
    "$jre_generator" "$work/generated"

module_path="$work/jars:$work/lib:$junit_jar:$hamcrest_jar:$kotlin_home/lib/kotlin-stdlib.jar"
dependencies=("$work"/lib/*.jar "$junit_jar" "$hamcrest_jar")
classpath=$(IFS=:; printf '%s' "${dependencies[*]}")

compile_module() {
    local module=$1 version=$2
    local module_name=org.${module//-/.}
    local sources="$work/sources/$module" classes="$work/classes/$module"
    local archive="$work/jars/$module-$version.jar"
    local main="$module/src/main"
    local -a jar_args=()

    mkdir -p "$sources" "$classes"
    for source_set in java java9 java17; do
        if [[ -d "$main/$source_set" ]]; then
            cp -pr "$main/$source_set/." "$sources/"
        fi
    done
    if [[ "$module" == junit-jupiter-api ]]; then
        cp -p "$work/generated/org/junit/jupiter/api/condition/JRE.java" \
            "$sources/org/junit/jupiter/api/condition/"
    fi
    find "$sources" -name '*.java' | LC_ALL=C sort > "$sources/sources.txt"
    if [[ -s "$sources/sources.txt" ]]; then
        javac --release 17 -encoding UTF-8 -proc:none -cp "$classpath" \
            -d "$classes" @"$sources/sources.txt"
    fi
    if [[ -d "$main/kotlin" ]]; then
        "$kotlin_home/bin/kotlinc" -Xjdk-release=17 -module-name "$module" \
            -cp "$classes:$classpath" -d "$classes" "$main/kotlin"
    fi
    if [[ -d "$main/resources" ]]; then
        cp -pr "$main/resources/." "$classes/"
    fi

    javac --release 17 -proc:none --module-path "$module_path" \
        --patch-module "$module_name=$classes" -d "$classes" \
        "$module/src/module/$module_name/module-info.java"
    if [[ "$module" == junit-platform-console ]]; then
        jar_args+=(--main-class org.junit.platform.console.ConsoleLauncher)
    fi
    printf 'Implementation-Version: %s\n' "$version" > "$work/manifest.mf"
    jar --create --file "$archive" --module-version "$version" \
        --manifest "$work/manifest.mf" "${jar_args[@]}" -C "$classes" .
    classpath="$classpath:$archive"
}

compile_module junit-platform-commons "$platform_version"
compile_module junit-platform-engine "$platform_version"
compile_module junit-platform-launcher "$platform_version"
compile_module junit-platform-reporting "$platform_version"
compile_module junit-platform-console "$platform_version"
compile_module junit-platform-jfr "$platform_version"
compile_module junit-platform-suite-api "$platform_version"
compile_module junit-platform-suite-commons "$platform_version"
compile_module junit-platform-suite-engine "$platform_version"
compile_module junit-platform-suite "$platform_version"
compile_module junit-platform-runner "$platform_version"
compile_module junit-platform-testkit "$platform_version"
compile_module junit-jupiter-api "$jupiter_version"
compile_module junit-jupiter-params "$jupiter_version"
compile_module junit-jupiter-engine "$jupiter_version"
compile_module junit-jupiter-migrationsupport "$jupiter_version"
compile_module junit-jupiter "$jupiter_version"
compile_module junit-vintage-engine "$jupiter_version"
