# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 4.6-14

Name:           ap-loader
Version:        4.6.14
Release:        %autorelease
Summary:        Java loader for the system async-profiler
License:        Apache-2.0
URL:            https://github.com/jvm-profiling-tools/ap-loader
VCS:            git:https://github.com/jvm-profiling-tools/ap-loader.git
#!RemoteAsset:  sha256:5c6c9cda0986161e88bb06870a600921e9216030b64cbf0d4d5bd32de0568b9c
Source0:        https://codeload.github.com/jvm-profiling-tools/ap-loader/tar.gz/refs/tags/%{upstream_version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:c1a37c4f3e7b5eb3933cc9d911db013d391855f1e08129b8384e5c42ffc56a88
Source1:        https://maven.aliyun.com/repository/central/me/bechberger/ap-loader-all/%{upstream_version}/ap-loader-all-%{upstream_version}.pom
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
%autosetup -p1 -n ap-loader-%{upstream_version}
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
