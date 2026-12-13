#!/bin/bash
# SPDX-License-Identifier: MulanPSL-2.0
# Build both stages with the same source selection and Java target.
set -euo pipefail

version=$1
line=${version%.*}
root="$PWD/scala-$version"
xml="$PWD/scala-xml-$2"
target="$PWD/target/$line"
seed="/usr/libexec/scala${line/./}-bootstrap"

case $line in
    2.12)
        deps=$(xmvn-resolve -c org.scala-lang.modules:scala-asm org.apache.ant:ant jline:jline)
        frontend=src/repl-jline
        xml_sources=scala-2.12
        engine='scala.tools.nsc.interpreter.Scripted$Factory'
        fsc=scala.tools.nsc.CompileClient
        launcher=src/compiler/scala/tools/ant/templates/tool-unix.tmpl
        banner=shell.welcome
        ;;
    2.13)
        deps=$(xmvn-resolve -c org.scala-lang.modules:scala-asm io.github.java-diff-utils:java-diff-utils \
            org.jline:jline-reader org.jline:jline-builtins org.jline:jline-terminal org.jline:jline-terminal-jni)
        frontend=src/repl-frontend
        xml_sources=scala-2.13+
        engine='scala.tools.nsc.interpreter.shell.Scripted$Factory'
        fsc=scala.tools.nsc.fsc.CompileClient
        launcher=src/compiler/templates/tool-unix.tmpl
        banner=shell.banner
        ;;
    *) exit 1 ;;
esac

compile_module() {
    local module=$1 cp=$2
    shift 2
    local classes="$out/$module" sources="$out/$module.sources"
    mkdir -p "$classes"
    find "$@" -type f \( -name '*.scala' -o -name '*.java' \) | LC_ALL=C sort > "$sources"
    java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$compiler" scala.tools.nsc.Main -release:8 -encoding UTF-8 \
        -classpath "$cp" -d "$classes" @"$sources"
    if grep '\.java$' "$sources" > "$out/$module.java"; then
        javac --release 8 -encoding UTF-8 -cp "$classes:$cp" -d "$classes" @"$out/$module.java"
    fi
}

pack_module() {
    local module=$1 artifact=$2 name=$3 release=$4
    local classes="$out/$module"
    if [[ $module == xml ]]; then
        echo "version.number=$release" > "$classes/scala-xml.properties"
    else
        printf 'version.number=%s\nmaven.version.number=%s\nosgi.version.number=%s\n' \
            "$release" "$release" "$release" > "$classes/$module.properties"
    fi
    if [[ $module == compiler ]]; then
        sed -n 's/^ *copyrightString := "\(.*\)",$/copyright.string=\1/p' project/VersionUtil.scala \
            >> "$classes/compiler.properties"
        awk -v key="$banner" '
            /shell(Banner|Welcome)String :=/ { active=1; printf "%s=", key; next }
            active {
                sub(/^[ ]*\|/, "")
                end=sub(/""".*/, "")
                gsub(/\\/, "&&")
                printf "%%n%s", $0
                if (end) { print ""; exit }
            }
        ' project/VersionUtil.scala >> "$classes/compiler.properties"
        cat versions.properties "$classes/compiler.properties" > "$classes/scala-buildcharacter.properties"
        mkdir -p "$classes/META-INF/services"
        echo "$engine" > "$classes/META-INF/services/javax.script.ScriptEngineFactory"
    fi
    cp -p LICENSE NOTICE "$classes/"
    printf 'Automatic-Module-Name: %s\nImplementation-Version: %s\n' \
        "$name" "$release" > "$out/$module.mf"
    jar --create --file "$out/$artifact.jar" --manifest "$out/$module.mf" -C "$classes" .
}

# STARR is used only for the initial compiler. The final compiler, library,
# reflection and XML artifacts are rebuilt by that compiler from source.
for stage in first final; do
    out="$target/$stage"
    compiler="$seed/*"
    if [[ $stage == final ]]; then
        compiler="$seed/*:$deps"
    fi
    echo "Building Scala $version ($stage) with $seed"
    cd "$root"
    compile_module library "$seed/scala-library.jar" src/library
    pack_module library scala-library scala.library "$version"
    compile_module reflect "$out/scala-library.jar" src/reflect
    pack_module reflect scala-reflect scala.reflect "$version"
    cd "$xml"
    compile_module xml "$out/scala-library.jar" shared/src/main/{scala,scala-2,"$xml_sources"}
    pack_module xml scala-xml scala.xml "$2"
    cd "$root"
    cp="$out/scala-library.jar:$out/scala-reflect.jar:$deps"
    if [[ $line == 2.12 ]]; then
        cp="$cp:$out/scala-xml.jar"
    fi
    projects=(src/compiler src/interactive src/scaladoc src/repl "$frontend")
    compile_module compiler "$cp" "${projects[@]}"
    for project in "${projects[@]}"; do
        (cd "$project" && find . -type f ! -name '*.java' ! -name '*.scala' \
            -exec cp --parents {} "$out/compiler/" \;)
    done
    pack_module compiler scala-compiler scala.tools.nsc "$version"
    seed="$out"
done

compiler="$out/*:$deps"
compile_module scalap "$compiler" src/scalap
cp -p src/scalap/decoder.properties "$out/scalap/"
pack_module scalap scalap scala.tools.scalap "$version"
printf '%s\n' "$deps" > "$target/deps"

# Expand the upstream Unix launcher templates as in project/ScalaTool.scala.
mkdir -p "$target/bin"
for tool in scala scalac scaladoc scalap fsc; do
    case $tool in
        scala) main=scala.tools.nsc.MainGenericRunner ;;
        scalac) main=scala.tools.nsc.Main ;;
        scaladoc) main=scala.tools.nsc.ScalaDoc ;;
        scalap) main=scala.tools.scalap.Main ;;
        fsc) main=$fsc ;;
    esac
    sed -e "s/@class@/$main/g" -e 's/@javaflags@/-Xmx256M -Xms32M/g' \
        -e 's/@properties@//g;s/@toolflags@//g;s/@classpath@//g;s/@@/@/g' \
        "$launcher" > "$target/bin/$tool"
done
