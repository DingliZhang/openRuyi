# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The upstream "Release 1.1" commit has no Git tag.
%global commit b0d45aec8ac4c231aa35c1ea51955270824c4278

Name:           jpam
Version:        1.1
Release:        %autorelease
Summary:        Java bindings for Linux-PAM
License:        Apache-2.0
URL:            https://github.com/gregrluck/jpam
VCS:            git:https://github.com/gregrluck/jpam.git
#!RemoteAsset:  sha256:656eedf988b4ccc3c3e4ec92314074d5af72fe882f281338a2c06d019645c41f
Source0:        https://codeload.github.com/gregrluck/jpam/tar.gz/%{commit}#/%{name}-%{commit}.tar.gz
BuildSystem:    maven

# Load Linux-PAM by its runtime sonames.
Patch0:         2000-load-linux-pam-runtime-libraries.patch
# Keep PAM conversation data local and omit credentials from diagnostics.
Patch1:         2001-protect-pam-conversation-data.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  gcc
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  pam-devel

# The Pam class loads this JNI bridge to the system PAM library.
%global __provides_exclude_from ^%{_libdir}/libjpam[.]so$

%description
JPam provides Java and JAAS bindings for Pluggable Authentication
Modules. The JNI library uses the system PAM service configuration.

%prep
%setup -q -n %{name}-%{commit}
# Normalize trailing blanks in the upstream loader before applying the patches.
sed -i 's/[[:blank:]]*$//' src/main/c/Pam.c
%autopatch -p1
rm -rf tools
%pom_xpath_remove "pom:dependency[pom:scope='test']"
%pom_xpath_remove pom:reporting
%pom_xpath_remove pom:build
%pom_add_plugin :maven-compiler-plugin . '
  <configuration>
    <compilerArgs><arg>-h</arg><arg>target/jni</arg></compilerArgs>
  </configuration>'

%build -a
%{__cc} %{build_cflags} -fPIC -shared %{build_ldflags} -Wl,-z,defs \
    -Itarget/jni -I%{java_home}/include -I%{java_home}/include/linux \
    src/main/c/Pam.c -o target/libjpam.so -lpam -ldl

%install -a
install -Dpm 0755 target/libjpam.so %{buildroot}%{_libdir}/libjpam.so

%files -f .mfiles
%doc src/main/dist/CHANGELOG.txt
%license src/site/resources/LICENSE.txt
%{_libdir}/libjpam.so

%changelog
%autochangelog
