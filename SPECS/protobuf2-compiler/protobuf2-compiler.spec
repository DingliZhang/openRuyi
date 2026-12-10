# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global protoc_dir %{_libdir}/protobuf2

Name:           protobuf2-compiler
Version:        2.5.0
Release:        %autorelease
Summary:        Protocol Buffers 2 compiler for version-matched code generation
License:        BSD-3-Clause
URL:            https://protobuf.dev/
VCS:            git:https://github.com/protocolbuffers/protobuf.git
#!RemoteAsset:  sha256:c55aa3dc538e6fd5eaf732f4eb6b98bdcb7cedb5b91d3b5bdcf29c98c293f58e
Source0:        https://github.com/protocolbuffers/protobuf/releases/download/v%{version}/protobuf-%{version}.tar.gz

BuildRequires:  config
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(zlib)

%description
The Protocol Buffers 2 compiler generates sources for applications that retain
compatibility with the corresponding legacy Java runtime, such as Apache HBase.
It uses a versioned installation path.

%prep
%autosetup -n protobuf-%{version}
cp -p %{_bindir}/config.guess .
cp -p %{_bindir}/config.sub .
cp -p %{_bindir}/config.guess gtest/build-aux/config.guess
cp -p %{_bindir}/config.sub gtest/build-aux/config.sub
python3 - <<'PYPROTO2RISCV'
from pathlib import Path
p = Path('src/google/protobuf/stubs/platform_macros.h')
s = p.read_text()
old = '#elif defined(__pnacl__)\n#define GOOGLE_PROTOBUF_ARCH_32_BIT 1'
new = '#elif defined(__riscv) && (__riscv_xlen == 64)\n#define GOOGLE_PROTOBUF_ARCH_RISCV64 1\n#define GOOGLE_PROTOBUF_ARCH_64_BIT 1\n' + old
assert old in s
p.write_text(s.replace(old, new, 1))
p = Path('src/google/protobuf/stubs/atomicops.h')
s = p.read_text()
old = '#elif defined(GOOGLE_PROTOBUF_ARCH_MIPS)\n#include <google/protobuf/stubs/atomicops_internals_mips_gcc.h>'
new = '#elif defined(GOOGLE_PROTOBUF_ARCH_RISCV64)\n#include <google/protobuf/stubs/atomicops_internals_pnacl.h>\n' + old
assert old in s
p.write_text(s.replace(old, new, 1))
PYPROTO2RISCV

%build
%configure --disable-shared --enable-static --prefix=%{protoc_dir}
%make_build

%install
install -Dpm0755 src/protoc %{buildroot}%{protoc_dir}/bin/protoc
install -d %{buildroot}%{_libexecdir}/protobuf2
ln -rs %{buildroot}%{protoc_dir}/bin/protoc %{buildroot}%{_libexecdir}/protobuf2/protoc

# Install only the standard schema files needed as compiler inputs. The
# compiler links Protobuf statically, so no C++ development files are required.
find src/google/protobuf -type f -name '*.proto' -printf '%%P\n' | while IFS= read -r schema; do
    install -Dpm0644 "src/google/protobuf/${schema}" \
        "%{buildroot}%{protoc_dir}/include/google/protobuf/${schema}"
done
find %{buildroot}%{protoc_dir}/include -type f -name '*.proto' -printf '%%p\n' | \
    LC_ALL=C sort | sed 's|^%{buildroot}||' > schemas.files

%check
test "$(%{buildroot}%{_libexecdir}/protobuf2/protoc --version)" = "libprotoc %{version}"
ldd %{buildroot}%{protoc_dir}/bin/protoc > protoc-dependencies.txt
! grep -E 'libprotobuf.*\.so|not found' protoc-dependencies.txt
echo 'message Empty {}' > empty.proto
%{buildroot}%{protoc_dir}/bin/protoc --cpp_out=. empty.proto
test -s empty.pb.cc

%files -f schemas.files
%doc CHANGES.txt README.txt
%license COPYING.txt
%dir %{protoc_dir}
%{protoc_dir}/bin/
%{_libexecdir}/protobuf2/
%dir %{protoc_dir}/include
%dir %{protoc_dir}/include/google
%dir %{protoc_dir}/include/google/protobuf

%changelog
%autochangelog
