# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ap-loader
Version:        4.0.10
Release:        %autorelease
Summary:        Java loader for the system async-profiler
License:        Apache-2.0
URL:            https://github.com/jvm-profiling-tools/ap-loader
VCS:            git:https://github.com/jvm-profiling-tools/ap-loader.git
#!RemoteAsset:  sha256:d72a60aaf3aa62feee056a328a5e56308032e6ca0a2f280a919949cad6529a6e
Source0:        https://codeload.github.com/jvm-profiling-tools/ap-loader/tar.gz/refs/tags/4.0-10#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:7d08cd1ea885ee2d67134cdf539d08efc960015bafb94653f7e33f165e95cc0e
Source1:        https://maven.aliyun.com/repository/central/me/bechberger/ap-loader-all/4.0-10/ap-loader-all-4.0-10.pom
# Resolve the native profiler and launcher installed by the system package.
Patch2000:      2000-system-async-profiler.patch
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(tools.profiler:async-profiler)

%description
AP Loader locates the async-profiler shared library and provides the
loader API used by the Spark profiler. It uses the system profiler and
Java binding supplied by the distribution.

%prep
%autosetup -p1 -n ap-loader-4.0-10
cp -p %{SOURCE1} pom.xml
%pom_add_dep tools.profiler:async-profiler
sed -i 's|@PROFILER_HOME@|%{_libdir}/async-profiler|g' src/main/java/one/profiler/AsyncProfilerLoader.java

%build
mkdir -p classes/libs
rpm -q --qf '%%{VERSION}\n' --whatprovides 'mvn(tools.profiler:async-profiler)' > classes/libs/ap-version
javac -encoding UTF-8 --release 8 -classpath %{_prefix}/lib/java/async-profiler/async-profiler.jar \
    -d classes src/main/java/one/profiler/AsyncProfilerLoader.java
jar --create --file ap-loader.jar -C classes .
%mvn_artifact pom.xml ap-loader.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
