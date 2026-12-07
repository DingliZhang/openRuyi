#!/usr/bin/bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

set -euo pipefail

dist=$(realpath "$1")
native_platform=$(realpath "$2")/native-platform
file_events=$(realpath "$3")
native_platform_version=$4
file_events_version=$5
case "$6" in
    x86_64) platform_arch=amd64; file_events_arch=x86_64 ;;
    aarch64|riscv64) platform_arch=$6; file_events_arch=$6 ;;
    *) printf 'Unsupported architecture %s\n' "$6" >&2; exit 1 ;;
esac
native_platform_jar="$dist/lib/native-platform-$native_platform_version.jar"
file_events_jar="$dist/lib/gradle-fileevents-$file_events_version.jar"
java_home=$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")
work="$PWD/build-rpm/native"

read -r -a cxx_flags <<< "${CXXFLAGS:-}"
read -r -a ld_flags <<< "${LDFLAGS:-}"
read -r -a curses_cflags <<< "$(pkg-config --cflags ncursesw)"
read -r -a curses_libs <<< "$(pkg-config --libs ncursesw)"
jni_flags=(-I"$java_home/include" -I"$java_home/include/linux")
cxx=${CXX:-g++}

mkdir -p "$work"/{platform-classes,platform-headers,events-classes,events-headers}
mkdir -p "$work/platform-java/net/rubygrapefruit/platform/internal/jni"
mkdir -p "$work/events-java/org/gradle/fileevents/internal"

# Match the version checked by the upstream Java native-platform loader.
native_hash=$(javap -constants -cp "$native_platform_jar" \
    net.rubygrapefruit.platform.internal.jni.NativeVersion |
    sed -n 's/.*String VERSION = "\([0-9a-f]\{64\}\)";/\1/p')
test -n "$native_hash"
printf '#define NATIVE_VERSION "%s"\n' "$native_hash" > "$work/platform-headers/native_platform_version.h"
cat > "$work/platform-java/net/rubygrapefruit/platform/internal/jni/NativeVersion.java" <<EOF
package net.rubygrapefruit.platform.internal.jni;
public interface NativeVersion {
    String VERSION = "$native_hash";
}
EOF
find "$native_platform/src/main/java" "$work/platform-java" -name '*.java' |
    LC_ALL=C sort > "$work/platform.sources"
javac --release 17 -proc:none -cp "$dist/lib/*" \
    -d "$work/platform-classes" -h "$work/platform-headers" @"$work/platform.sources"

platform_id="linux-$platform_arch"
platform_resources="$work/platform-resources"
curses_resources="$work/curses-resources"
platform_resource="$platform_resources/net/rubygrapefruit/platform/$platform_id"
curses_resource="$curses_resources/net/rubygrapefruit/platform/$platform_id-ncurses6"
mkdir -p "$platform_resource" "$curses_resource"

platform_flags=(-D_FILE_OFFSET_BITS=64 -I"$work/platform-headers" -I"$native_platform/src/shared/headers")
"$cxx" -shared -fPIC "${cxx_flags[@]}" "${jni_flags[@]}" "${platform_flags[@]}" \
    "$native_platform/src/shared/cpp/generic.cpp" \
    "$native_platform/src/shared/cpp/generic_posix.cpp" \
    "$native_platform/src/shared/cpp/unix_strings.cpp" \
    "$native_platform/src/main/cpp/posix.cpp" \
    "$native_platform/src/main/cpp/linux.cpp" \
    -o "$platform_resource/libnative-platform.so" "${ld_flags[@]}"
"$cxx" -shared -fPIC "${cxx_flags[@]}" "${jni_flags[@]}" "${platform_flags[@]}" "${curses_cflags[@]}" \
    "$native_platform/src/curses/cpp/curses.cpp" \
    -o "$curses_resource/libnative-platform-curses.so" "${ld_flags[@]}" "${curses_libs[@]}"

for platform_alias in "native-platform-$platform_id" "native-platform-$platform_id-ncurses6"; do
    cat > "$dist/lib/$platform_alias.properties" <<EOF
alias.group=net.rubygrapefruit
alias.name=$platform_alias
alias.version=$native_platform_version
dependencies=
jarFile=$platform_alias-$native_platform_version.jar
EOF
done
jar --create --file "$dist/lib/native-platform-$platform_id-$native_platform_version.jar" \
    -C "$platform_resources" .
jar --create --file "$dist/lib/native-platform-$platform_id-ncurses6-$native_platform_version.jar" \
    -C "$curses_resources" .

if [[ "$platform_arch" == riscv64 ]]; then
    sed -i 's/^dependencies=.*/&,native-platform-linux-riscv64,native-platform-linux-riscv64-ncurses6/' \
        "$dist/lib/native-platform.properties"
fi

printf '#define FILE_EVENTS_VERSION "%s"\n' "$file_events_version" > "$work/events-headers/fileevents_version.h"
cat > "$work/events-java/org/gradle/fileevents/internal/FileEventsVersion.java" <<EOF
package org.gradle.fileevents.internal;
public class FileEventsVersion {
    public static final String VERSION = "$file_events_version";
}
EOF
find "$file_events/src/main/java" "$work/events-java" -name '*.java' |
    LC_ALL=C sort > "$work/events.sources"
javac --release 17 -proc:none -cp "$dist/lib/*" \
    -d "$work/events-classes" -h "$work/events-headers" @"$work/events.sources"

events_resources="$work/events-resources"
events_resource="$events_resources/net/rubygrapefruit/platform/$file_events_arch-linux-gnu"
mkdir -p "$events_resource"
"$cxx" -std=c++17 -shared -fPIC -pthread "${cxx_flags[@]}" "${jni_flags[@]}" \
    -I"$work/events-headers" -I"$file_events/src/main/headers" \
    "$file_events/src/main/cpp/fileevents_version.cpp" \
    "$file_events/src/main/cpp/generic_fsnotifier.cpp" \
    "$file_events/src/main/cpp/jni_support.cpp" \
    "$file_events/src/main/cpp/linux_fsnotifier.cpp" \
    "$file_events/src/main/cpp/logging.cpp" \
    "$file_events/src/main/cpp/services.cpp" \
    -o "$events_resource/libgradle-fileevents.so" "${ld_flags[@]}"
jar --update --file "$file_events_jar" -C "$work/events-classes" . -C "$events_resources" .
