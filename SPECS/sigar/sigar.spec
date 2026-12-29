# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global sigar_arch %{lua:local a=rpm.expand("%{_arch}");print((a=="x86_64" and "amd64" or a).."-linux")}

Name:           sigar
Version:        1.6.4
Release:        %autorelease
Summary:        System Information Gatherer and Reporter
License:        Apache-2.0
URL:            https://github.com/hyperic/sigar
VCS:            git:https://github.com/hyperic/sigar.git
#!RemoteAsset:  sha256:179b04c1eb7e10e50632e1f8c8d25c1bc4d35259f2976bc72686ecfa79a0052e
Source0:        https://codeload.github.com/hyperic/sigar/tar.gz/refs/tags/sigar-%{version}#/sigar-%{version}.tar.gz
# Handle RISC-V CPU descriptions in the Linux SIGAR backend.
Patch2001:      2001-linux-cpuinfo-riscv.patch

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  libtirpc-devel
BuildRequires:  maven-local
BuildRequires:  perl
BuildRequires:  mvn(ch.qos.reload4j:reload4j)

Requires:       mvn(ch.qos.reload4j:reload4j)

# SigarLoader loads the platform-specific library for the Java API.
%global __provides_exclude_from ^%{_libdir}/libsigar-%{sigar_arch}[.]so$

%description
The Hyperic SIGAR Java API and Linux native library provide access to
process, network, CPU and system resource statistics.

%prep
%autosetup -p1 -n sigar-sigar-%{version}

# Fill in the upstream templates without running the Ant SCM tasks.
build_date=$(date -ud "@${SOURCE_DATE_EPOCH:-0}" +%%F)
IFS=. read -r major minor maint <<< "%{version}"
for f in src/sigar_version.c bindings/java/src/org/hyperic/sigar/SigarVersion.java
do
    sed -e "s/@@BUILD_DATE@@/$build_date/g" \
        -e 's/@@SCM_REVISION@@/sigar-%{version}/g' \
        -e 's/@@VERSION_STRING@@/%{version}/g' \
        -e "s/@@VERSION_MAJOR@@/$major/g" \
        -e "s/@@VERSION_MINOR@@/$minor/g" \
        -e "s/@@VERSION_MAINT@@/$maint/g" \
        -e 's/@@VERSION_BUILD@@/0/g' \
        -e 's/@@ARCHNAME@@/%{sigar_arch}/g' \
        -e 's/@@ARCHLIB@@/libsigar-%{sigar_arch}.so/g' \
        -e 's/@@BINNAME@@/sigar/g' "$f.in" > "$f"
done

%build
pushd bindings/java
mkdir -p build/src classes
perl -Mlib=.. -MSigarWrapper -e generate Java build/src
find hyperic_jni/src src build/src -name '*.java' \
    ! -path '*/test/*' ! -name '*Task.java' | sort > sources
javac -source 8 -target 8 -encoding UTF-8 \
    -classpath "$(build-classpath reload4j/reload4j)" -d classes @sources
jar --create --file ../../sigar.jar -C classes .
popd
%mvn_artifact org.hyperic:sigar:%{version} sigar.jar

# SIGAR implements its token scanners using GNU inline definitions.
%{__cc} %{build_cflags} -fPIC -std=gnu17 -fcommon -fgnu89-inline -shared \
    -I%{java_home}/include -I%{java_home}/include/linux \
    -Iinclude -Isrc/os/linux -I%{_includedir}/tirpc -include sys/sysmacros.h \
    -Ibindings/java/src/jni -Ibindings/java/build/src \
    -D_FILE_OFFSET_BITS=64 -D_GNU_SOURCE \
    src/sigar*.c src/os/linux/*.c bindings/java/src/jni/javasigar.c \
    %{build_ldflags} -Wl,-z,defs -o libsigar-%{sigar_arch}.so \
    -ldl -lm -lpthread -ltirpc

%install
%mvn_install
install -Dpm0755 libsigar-%{sigar_arch}.so %{buildroot}%{_libdir}/libsigar-%{sigar_arch}.so

%files -f .mfiles
%doc README AUTHORS
%license LICENSE NOTICE
%{_libdir}/libsigar-%{sigar_arch}.so

%changelog
%autochangelog
