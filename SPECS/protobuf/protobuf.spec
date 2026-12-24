# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond java 1
%bcond tests 0

Name:           protobuf
Version:        36.2
Release:        %autorelease
Summary:        Protocol Buffers - Google's data interchange format
License:        BSD-3-Clause
URL:            https://github.com/protocolbuffers/protobuf
VCS:            git:https://github.com/protocolbuffers/protobuf
#!RemoteAsset:  sha256:3d9642a662d10e68ebae5e53f14dcce5105684212d5078f8e0d47d1ab3ae6b64
Source0:        https://github.com/protocolbuffers/protobuf/releases/download/v%{version}/%{name}-%{version}.tar.gz
%if %{with java}
%global java_version 4.%{version}
# The release POMs contain the expanded values of the Bazel templates.
#!RemoteAsset:  sha256:7cd42e582feff394c96db4b33714f19eba189691cfe84c34d774b6865bb1d923
Source1:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-java/%{java_version}/protobuf-java-%{java_version}.pom
#!RemoteAsset:  sha256:c84538e48562849ee3ad5df5f00b45ec77bc7c0512f6cbfb42234890329f4f48
Source2:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-javalite/%{java_version}/protobuf-javalite-%{java_version}.pom
#!RemoteAsset:  sha256:2d930e7ad9cdd58f6f23d29b379458f3a37ebaa817a6586a7c492bddd88240d9
Source3:        https://maven.aliyun.com/repository/central/com/google/protobuf/protobuf-java-util/%{java_version}/protobuf-java-util-%{java_version}.pom
%endif
BuildSystem:    cmake

BuildOption(conf):  -Dprotobuf_BUILD_TESTS=%{?with_tests:ON}%{!?with_tests:OFF}
BuildOption(conf):  -Dprotobuf_LOCAL_DEPENDENCIES_ONLY=ON

BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
%if %{with tests}
BuildRequires:  pkgconfig(gmock)
BuildRequires:  pkgconfig(gtest)
%endif
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  pkgconfig(absl_absl_check)
BuildRequires:  pkgconfig(absl_absl_log)
BuildRequires:  pkgconfig(absl_algorithm)
BuildRequires:  pkgconfig(absl_base)
BuildRequires:  pkgconfig(absl_bind_front)
BuildRequires:  pkgconfig(absl_bits)
BuildRequires:  pkgconfig(absl_btree)
BuildRequires:  pkgconfig(absl_cleanup)
BuildRequires:  pkgconfig(absl_cord)
BuildRequires:  pkgconfig(absl_core_headers)
BuildRequires:  pkgconfig(absl_debugging)
BuildRequires:  pkgconfig(absl_die_if_null)
BuildRequires:  pkgconfig(absl_dynamic_annotations)
BuildRequires:  pkgconfig(absl_flags)
BuildRequires:  pkgconfig(absl_flat_hash_map)
BuildRequires:  pkgconfig(absl_flat_hash_set)
BuildRequires:  pkgconfig(absl_function_ref)
BuildRequires:  pkgconfig(absl_hash)
BuildRequires:  pkgconfig(absl_layout)
BuildRequires:  pkgconfig(absl_log_globals)
BuildRequires:  pkgconfig(absl_log_initialize)
BuildRequires:  pkgconfig(absl_log_severity)
BuildRequires:  pkgconfig(absl_memory)
BuildRequires:  pkgconfig(absl_node_hash_map)
BuildRequires:  pkgconfig(absl_node_hash_set)
BuildRequires:  pkgconfig(absl_optional)
BuildRequires:  pkgconfig(absl_random_distributions)
BuildRequires:  pkgconfig(absl_random_random)
BuildRequires:  pkgconfig(absl_span)
BuildRequires:  pkgconfig(absl_status)
BuildRequires:  pkgconfig(absl_statusor)
BuildRequires:  pkgconfig(absl_strings)
BuildRequires:  pkgconfig(absl_synchronization)
BuildRequires:  pkgconfig(absl_time)
BuildRequires:  pkgconfig(absl_type_traits)
BuildRequires:  pkgconfig(absl_utility)
BuildRequires:  pkgconfig(absl_variant)
BuildRequires:  pkgconfig(zlib)
%if %{with java}
BuildRequires:  ant
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
%endif

%description
Protocol Buffers are a way of encoding structured data in an efficient yet
extensible format. Google uses Protocol Buffers for almost all of its internal
RPC protocols and file formats.

%package        devel
Summary:        Header files, libraries and development documentation for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(zlib)
Provides:       libprotobuf-devel = %{version}-%{release}
Provides:       protobuf-compiler = %{version}-%{release}

%description    devel
Protocol Buffers are a way of encoding structured data in an efficient yet
extensible format. Google uses Protocol Buffers for almost all of its internal
RPC protocols and file formats.

%if %{with java}
%package        java
Version:        %{java_version}
Summary:        Java runtime for Protocol Buffers
BuildArch:      noarch

%description    java
The Java runtime reads and writes messages generated by protoc.

%package        javalite
Version:        %{java_version}
Summary:        Lightweight Protocol Buffers runtime for Java
BuildArch:      noarch

%description    javalite
The lite runtime supports generated messages without reflection or descriptors.

%package        java-util
Version:        %{java_version}
Summary:        Protocol Buffers utilities for Java
BuildArch:      noarch

%description    java-util
Utilities for JSON conversion, field masks and common Protocol Buffers types.

%prep -a
cp -p %{SOURCE1} java/core/pom.xml
cp -p %{SOURCE2} java/lite/pom.xml
cp -p %{SOURCE3} java/util/pom.xml
%pom_disable_module kotlin java
%pom_disable_module kotlin-lite java
%pom_remove_plugin :animal-sniffer-maven-plugin java
%pom_xpath_remove 'pom:dependencies/pom:dependency[pom:scope="runtime"]/pom:scope' java/util

for module in core lite util; do
    %pom_xpath_set pom:packaging bundle "java/$module"
done

# Reuse the official lite source list.
sed -n '/^LITE_SRCS = \[/,/^\]/s/^[[:blank:]]*"\([^"]*\.java\)".*/\1/p' java/core/BUILD.bazel > lite-sources.list
while IFS= read -r source; do
    install -Dpm0644 "java/core/$source" "java/lite/$source"
done < lite-sources.list
sed -i 's/<exec executable=/<exec failonerror="true" executable=/' java/{core,lite,util}/generate-sources-build.xml

%build -a
# Use protoc and the shared libraries from this build for Java code generation.
export LD_LIBRARY_PATH="$PWD/%{__cmake_builddir}${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
for module in core lite util; do
    ant -f "java/$module/generate-sources-build.xml" \
        -Dprotoc="$PWD/%{__cmake_builddir}/protoc" \
        -Dprotobuf.source.dir="$PWD/src" \
        -Dprotobuf.java_source.dir="$PWD/java/core/src/main/resources" \
        -Dgenerated.sources.dir="$PWD/java/$module/src/main/java"
done
for module in core lite; do
    for schema in any api descriptor duration empty field_mask source_context struct timestamp type wrappers; do
        install -Dpm0644 "src/google/protobuf/$schema.proto" "java/$module/src/main/resources/google/protobuf/$schema.proto"
    done
done
install -Dpm0644 java/core/src/main/resources/google/protobuf/java_features.proto java/lite/src/main/resources/google/protobuf/java_features.proto
install -Dpm0644 src/google/protobuf/compiler/plugin.proto java/core/src/main/resources/google/protobuf/compiler/plugin.proto
%mvn_package :protobuf-javalite lite
%mvn_package :protobuf-java-util util
%mvn_build -j -f -- -f java/pom.xml

%install -a
# Keep the Java package as the base name for JARs, POMs and XMvn metadata.
xmvn-install -R .xmvn-reactor -n %{name}-java -d "%{buildroot}"
%endif

%check -p
# Re-execute death tests so child exit handlers cannot delete the parent test directory.
export GTEST_DEATH_TEST_STYLE=threadsafe

%files
%license LICENSE
%{_libdir}/lib*.so.*

%files devel
%{_libdir}/lib*.so
%doc CONTRIBUTORS.txt README.md
%license LICENSE
%{_bindir}/protoc*
%{_includedir}/google
%{_includedir}/upb
%{_includedir}/*.h
%{_libdir}/cmake/protobuf
%{_libdir}/cmake/utf8_range
%{_libdir}/pkgconfig/protobuf-lite.pc
%{_libdir}/pkgconfig/protobuf.pc
%{_libdir}/pkgconfig/upb.pc
%{_libdir}/pkgconfig/utf8_range.pc
# the UPB static lib is included, used for development
%{_libdir}/libupb.a

%if %{with java}
%files java -f .mfiles
%doc README.md
%license LICENSE

%files javalite -f .mfiles-lite
%license LICENSE

%files java-util -f .mfiles-util
%license LICENSE
%endif

%changelog
%autochangelog
