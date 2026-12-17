# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jnr-posix
Version:        3.1.15
Release:        %autorelease
Summary:        POSIX system calls for Java
License:        EPL-2.0 OR GPL-2.0-only OR LGPL-2.1-only
URL:            https://github.com/jnr/jnr-posix
VCS:            git:https://github.com/jnr/jnr-posix.git
#!RemoteAsset:  sha256:eef3aa5688fcae7af9021799dd320786955dc8eba61dde4fe4fbf848d5f50803
Source0:        https://codeload.github.com/jnr/%{name}/tar.gz/refs/tags/%{name}-%{version}#/%{name}-%{version}.tar.gz
# Backport the Linux RISC-V stat layout and I/O priority syscalls.
Patch1000:      1000-support-linux-riscv64.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.github.jnr:jnr-constants)
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
JNR POSIX provides Java bindings to operating system functions for files,
processes, signals, users, and groups. It uses JNR FFI for native calls.

%prep
%autosetup -n %{name}-%{name}-%{version} -p1
# The WebDAV extension is only used to deploy releases.
%pom_xpath_remove pom:build/pom:extensions
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin

# The upstream tests access FileDescriptor.fd and the channel behind it.
%pom_xpath_inject 'pom:profile[pom:id="non-windows-unit-tests"]//pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
    <argLine>--add-opens java.base/java.io=ALL-UNNAMED --add-opens java.base/sun.nio.ch=ALL-UNNAMED</argLine>'

%build -p
# ProcessTest requires finite soft and hard RLIMIT_NPROC values.
if [ "$(ulimit -Hu)" = unlimited ]; then
    if [ "$(ulimit -Su)" = unlimited ]; then
        ulimit -Su 65536
    fi
    ulimit -Hu "$(ulimit -Su)"
fi

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
