# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           f2j-arpack
Version:        0.1
Release:        %autorelease
Summary:        Java translations of BLAS, LAPACK and ARPACK
License:        BSD-3-Clause
URL:            https://f2j.sourceforge.net/
VCS:            git:https://github.com/jonathanschilling/f2j.git
#!RemoteAsset:  sha256:095e081b3100d7f04d4a83a54463825efdee0d6387c7cc9d8aabe82f2273a0e2
Source0:        https://codeload.github.com/jonathanschilling/f2j/tar.gz/refs/tags/jarpack0_1#/f2j-jarpack0_1.tar.gz
#!RemoteAsset:  sha256:980182957f365838488b7deb5e1dac58d10f577156c08bb5c8eb7ddf5e979950
Source1:        https://maven.aliyun.com/repository/central/net/sourceforge/f2j/arpack_combined_all/%{version}/arpack_combined_all-%{version}.pom
#!RemoteAsset:  sha256:0926566f9f406178d1214f8cc796e166b1213dd7c05e0c5b461a8b8ac9e50bbe
Source2:        https://raw.githubusercontent.com/opencollab/arpack-ng/3.9.1/COPYING#/f2j-arpack-LICENSE
#!RemoteAsset:  sha256:978539245c405775bf347b1256c36df4daf8b69a64b099e94b1d53742201621e
Source3:        https://raw.githubusercontent.com/Reference-LAPACK/lapack/v3.12.1/LICENSE#/f2j-lapack-LICENSE
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  autoconf
BuildRequires:  bison
BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  make
BuildRequires:  maven-local

%description
This library provides the single and double precision numerical routines
from BLAS, LAPACK and ARPACK as portable JVM bytecode. The Fortran sources
are translated at build time using F2J.

%prep
%autosetup -n f2j-jarpack0_1/f2j
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} LICENSE-ARPACK
cp -p %{SOURCE3} LICENSE-LAPACK

# Use JDK formatting and input routines instead of the legacy helpers.
rm util/org/j_paine/formatter/PrintfFormat.java util/org/netlib/util/EasyIn.java
sed -i 's/new PrintfFormat(fmtstr).sprintf(o)/String.format(java.util.Locale.ROOT, fmtstr, o)/g' util/org/j_paine/formatter/Formatter.java
sed -i 's/EasyIn.myCrappyReadLine()/new java.io.BufferedReader(new java.io.InputStreamReader(System.in)).readLine()/' util/org/netlib/util/Util.java
mkdir -p src/main/java
cp -a util/org src/main/java/

%build -p
# Build the release's Fortran translator and bytecode emitter locally.
(cd libbytecode && autoconf)
autoconf
CFLAGS="%{optflags} -std=gnu17 -fcommon" ./configure
%make_build -C libbytecode
make -C src f2java

# JARPACK includes only a subset of BLAS and LAPACK. Use the full JLAPACK
# sources in the same release, followed by the ARPACK utilities and drivers.
translator="$PWD/src/f2java"
out="$PWD/translated"
mkdir -p "$out" target/classes
translate() {
    (cd "$1" && "$translator" -c ".:$out" -p "org.netlib.$2" -o "$out" "$3")
}
translate jlapack-3.1.1/src/error_reporting err err.f
translate jlapack-3.1.1/src/blas blas blas.f
translate jlapack-3.1.1/src/lapack lapack lapack.f
translate jarpack/UTIL arpack util.f
translate jarpack/SRC arpack arpack.f
# f2java emits JVM jumps directly for Fortran control flow.
find translated -type f ! -name '*.class' -delete
cp -a translated/org target/classes/

%files -f .mfiles
%doc jarpack/README
%license LICENSE-ARPACK LICENSE-LAPACK

%changelog
%autochangelog
