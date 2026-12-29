# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           rxtx
Version:        2.2.0
Release:        %autorelease
Summary:        Java communications API and native serial and parallel port drivers
# RXTX is LGPL-2.1-or-later with its CommAPI linking exception.
# fuserImp.c carries a separate attribution and endorsement notice.
License:        LicenseRef-RXTX-2.1 AND LicenseRef-Almesberger-psmisc
URL:            https://github.com/rxtx/rxtx
VCS:            git:https://github.com/rxtx/rxtx.git
#!RemoteAsset:  sha256:d342cc14b518a172c9721f65af4dd29df155c9561476a96e110bc51a3bd14066
Source0:        https://codeload.github.com/rxtx/rxtx/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
# Handle variable-length port names and create lock probes atomically.
Patch2000:      2000-fix-serial-port-and-lock-handling.patch
# Build with Linux userspace headers and export the legacy version method.
Patch2001:      2001-update-linux-jni-compatibility.patch

BuildRequires:  automake
BuildRequires:  config
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local

# The gnu.io port drivers load these libraries through JNI.
%global __provides_exclude_from ^%{_libdir}/librxtx(I2C|Parallel|RS485|Raw|Serial)[.]so$

%description
RXTX provides the gnu.io Java communications API with Linux JNI
libraries for serial, parallel, I2C, raw I/O and RS485 ports.

%prep
%autosetup -p1
# The Mac OS installer is unrelated to the Linux drivers.
rm -rf contrib/MAcOSX
sed -n '/Copyright 1993-1998 Werner Almesberger. See file/,/^\*\//p' src/fuserImp.c > COPYING.psmisc
cp -p %{_bindir}/config.{guess,sub} .
cp -p %{_datadir}/automake-*/install-sh .
sed -i '/^#include <sys\/types.h>/a #include <sys/sysmacros.h>' src/SerialImp.c
sed -i 's/fprintf(stderr, msg);/fputs(msg, stderr);/g' src/*Imp.c

sed -E -i -e 's/message\[80\]/message[512]/g' \
    -e 's/snprintf\( message, 80,/snprintf(message, sizeof(message),/g' \
    -e 's/\bsprintf\( *message,/snprintf(message, sizeof(message),/g' src/SerialImp.c
# The concrete driver classes declare these JNI methods.
for driver in I2C Raw RS485; do
    sed -i "s/Java_gnu_io_${driver}Port_/Java_gnu_io_${driver}_/g" src/${driver}Imp.c
done

%build
export JAVA_HOME="$(dirname "$(dirname "$(readlink -f "$(command -v javac)")")")"
%configure
# The shipped Makefile relies on javah and Java 1.3 source compatibility.
mkdir classes headers
javac --release 8 -encoding ISO-8859-1 -h headers -d classes src/gnu/io/*.java
cat > manifest.mf <<'EOF'
Bundle-ManifestVersion: 2
Bundle-SymbolicName: gnu.io.rxtx
Bundle-Version: %{version}
Export-Package: gnu.io
EOF
jar cfm RXTXcomm.jar manifest.mf -C classes .
drivers="Serial Parallel I2C RS485"
# Raw port I/O uses the x86 sys/io.h functions.
%ifarch %{ix86} x86_64
drivers="$drivers Raw"
%endif
for driver in $drivers; do
    sources="src/${driver}Imp.c"
    if [ "$driver" = Serial ]; then
        sources="$sources src/fuserImp.c"
    fi
    %{__cc} %{build_cflags} -fPIC -shared -DHAVE_CONFIG_H \
        -I. -Iheaders -I"$JAVA_HOME/include" -I"$JAVA_HOME/include/linux" \
        $sources -pthread %{build_ldflags} -o "librxtx$driver.so"
done

%mvn_artifact org.rxtx:rxtx:%{version} RXTXcomm.jar
%mvn_file org.rxtx:rxtx RXTXcomm

%install
%mvn_install
install -Dpm 0755 -t %{buildroot}%{_libdir} librxtx*.so

%files -f .mfiles
%doc AUTHORS README
%license COPYING COPYING.psmisc
%{_libdir}/librxtx*.so

%changelog
%autochangelog
