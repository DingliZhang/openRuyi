#!/bin/bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

set -euo pipefail

asm_jar=$1
runtime_cp=$2
build=build-rpm
mkdir -p "$build"/{result,core,generator,injector,results,generated,generated-resources,tests}

find jcstress-result-gen/src/main/java -name '*.java' | LC_ALL=C sort > "$build/result.sources"
javac --release 17 -encoding UTF-8 -proc:none -d "$build/result" @"$build/result.sources"
java -cp "$build/result" org.openjdk.jcstress.ResultGenMain "$build/results/"

# The harness still compiles compatibility classes in sun.misc.
find jcstress-core/src/main/java "$build/results" -name '*.java' | LC_ALL=C sort > "$build/core.sources"
javac -source 8 -target 8 -encoding UTF-8 -proc:none -cp "$runtime_cp" \
    -d "$build/core" @"$build/core.sources"
cp -pr jcstress-core/src/main/resources/. "$build/core/"
rm -f "$build/core/sun/hotspot/WhiteBox.class"

find jcstress-test-gen/src/main/java -name '*.java' | LC_ALL=C sort > "$build/generator.sources"
javac --release 17 -encoding UTF-8 -proc:none -cp "$build/core:$runtime_cp" \
    -d "$build/generator" @"$build/generator.sources"
cp -pr jcstress-test-gen/src/main/resources/. "$build/generator/"
generator_cp="$build/generator:$build/core:$runtime_cp"
for chapter in 0a 0b 0c 0e 1a 1b 1c 1d 2a; do
    mkdir -p "$build/generated/$chapter"
    java -cp "$generator_cp" "org.openjdk.jcstress.chapters.Chapter${chapter}TestGenerator" \
        "$build/generated/$chapter/"
done
mkdir -p "$build/generated/2b"
java -cp "$generator_cp" org.openjdk.jcstress.TestGenMain \
    "$build/generated/2b/" "$build/generated-resources/"

find jcstress-samples/src/main/java tests-custom/src/main/java tests-chapter-*/src/main/java "$build/generated" \
    -name '*.java' ! -path 'tests-chapter-*/src/main/java/Test.java' | LC_ALL=C sort > "$build/tests.sources"
javac --release 17 -encoding UTF-8 -cp "$build/core:$runtime_cp" \
    -processorpath "$build/core:$runtime_cp" \
    -processor org.openjdk.jcstress.infra.processors.JCStressTestProcessor \
    -d "$build/tests" @"$build/tests.sources"
cp -pr "$build/generated-resources/." "$build/tests/"

find jcstress-contended-autoinjector/src/main/java -name '*.java' | LC_ALL=C sort > "$build/injector.sources"
javac --release 17 -encoding UTF-8 -proc:none -cp "$asm_jar" \
    -d "$build/injector" @"$build/injector.sources"
java -cp "$build/injector:$asm_jar" org.openjdk.jcstress.ContendedAutoInjectorMain "$build/tests/"
