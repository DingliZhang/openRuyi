# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond tests 1

Name:           javapackages-tools
Version:        6.5.1
Release:        %autorelease
Summary:        RPM macros and tools for Java packaging
License:        BSD-3-Clause
URL:            https://github.com/fedora-java/javapackages
#!RemoteAsset:  sha256:234bc496110e4ee334b589232c655426a57001aec187c1ff7316f0f838008947
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/javapackages-%{version}.tar.gz
BuildArch:      noarch
# Backport the gzip compression fix from https://github.com/fedora-java/javapackages/pull/160.
Patch0:         1000-set-gzip-compression-level.patch
# Downstream configuration for the XMvn 5 bootstrap toolchain.
Patch1:         2000-prefer-packaged-maven-artifacts.patch
# Downstream: OpenJDK provides capabilities with epochless feature versions.
Patch2:         2001-use-openruyi-java-dependency-versions.patch

BuildRequires:  coreutils
BuildRequires:  pkgconfig(python3)
BuildRequires:  python-srpm-macros
BuildRequires:  python3dist(lxml)
BuildRequires:  python3dist(setuptools)
BuildRequires:  rubygem-asciidoctor
%if %{with tests}
BuildRequires:  python3dist(pytest)
%endif

Requires:       coreutils
Requires:       findutils
Requires:       javapackages-filesystem = %{version}-%{release}

%description
Utilities and macros for managing Java archives, class paths, and Maven
artifacts in RPM packages.

%package        -n javapackages-filesystem
Summary:        Filesystem layout for Java packages

%description    -n javapackages-filesystem
Shared directories and RPM path macros for Java and Maven packages.

%package        -n javapackages-common
Summary:        Java packaging utilities and Maven macros
Requires:       %{name} = %{version}-%{release}
Requires:       python3-javapackages = %{version}-%{release}

%description    -n javapackages-common
RPM macros for configuring Maven builds and editing Maven POM files.

%package        -n maven-local
Summary:        Offline Maven build environment for RPM packages
Requires:       java-devel
Requires:       javapackages-common = %{version}-%{release}
Requires:       maven-lib
Requires:       xmvn
Requires:       mvn(org.apache.maven.plugins:maven-compiler-plugin)
Requires:       mvn(org.apache.maven.plugins:maven-jar-plugin)
Requires:       mvn(org.apache.maven.plugins:maven-resources-plugin)
Requires:       mvn(org.apache.maven.plugins:maven-surefire-plugin)
Requires:       mvn(org.fedoraproject.xmvn:xmvn-mojo)

%description    -n maven-local
Build environment for Maven projects that resolve artifacts from RPM
packages. It includes Maven packaging macros, dependency generators, and
plugins for processing resources, compiling sources, running tests, and
packaging JARs.

%package        -n python3-javapackages
Summary:        Python support for Java packaging
Requires:       python3dist(lxml)

%description    -n python3-javapackages
Python modules for reading and editing Java package metadata and Maven POMs.

%package        -n javapackages-compat
Summary:        Compatibility macros for Java packages
Requires:       %{name} = %{version}-%{release}

%description    -n javapackages-compat
Compatibility macros for packages that still use older Java packaging tools.

%prep
%autosetup -n javapackages-%{version} -p1
# Use the installed JDK and JNI library layout on openRuyi.
sed -i \
    -e 's|%%{_prefix}/lib/jvm|%%{_prefix}/lib64/jvm|g' \
    -e 's|%%{_prefix}/lib/java|%%{_prefix}/lib64/java|g' \
    macros.d/macros.javapackages-filesystem

%build
%configure \
    --pyinterpreter=%{_bindir}/python3 \
    --rpmmacrodir=%{_rpmmacrodir} \
    --rpmconfigdir=%{_rpmconfigdir} \
    --jvm=default=%{_prefix}/lib64/jvm/default-java \
    --without-gradle \
    --without-ivy \
    --with-generators
./build

%install
./install
# The upstream installer compiles both normal and optimized bytecode.
%{__brp_python_hardlink}
sort -u -o files-filesystem files-filesystem
ln -sfn ../../bin/abs2rel %{buildroot}%{_datadir}/java-utils/abs2rel.sh
sed -i 's/\.[17]$/&*/' files-tools files-common

%if %{with tests}
%check
./check
%endif

%files -f files-tools
%doc README.md
%license LICENSE

%files -n javapackages-filesystem -f files-filesystem
%license LICENSE

%files -n javapackages-common -f files-common
%license LICENSE

%files -n maven-local -f files-generators -f files-local-default

%files -n python3-javapackages -f files-python
%license LICENSE

%files -n javapackages-compat -f files-compat
%license LICENSE

%changelog
%autochangelog
