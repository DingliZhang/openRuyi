# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global hadoop_home   %{_libexecdir}/hadoop
%global java_home     %{_libdir}/jvm/java-25-openjdk
%global protobuf_home %{_libdir}/protobuf25

%global __provides_exclude_from ^%{hadoop_home}/lib/native/
%global __requires_exclude ^lib(hadoop|hdfs|hdfspp|nativetask)\\.so.*$

Name:           hadoop
Version:        3.5.0
Release:        %autorelease
Summary:        Distributed storage and data processing framework
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
URL:            https://hadoop.apache.org/
VCS:            git:https://github.com/apache/hadoop.git
#!RemoteAsset:  sha256:45328a7e5a8fb29ca8503f33e5f0269f8fbbce8824ec9127426aad6d1d9af023
Source0:        https://downloads.apache.org/hadoop/common/hadoop-%{version}/hadoop-%{version}-src.tar.gz

# Downstream: use the packaged GoogleTest for the offline libhdfspp build.
Patch2000:      2000-use-system-googletest.patch
# Downstream: exclude test fixtures from the distribution assemblies.
Patch2001:      2001-skip-test-fixtures-in-assemblies.patch

BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  grpc-java-protoc-plugin
BuildRequires:  gtest-devel
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  protobuf25-devel
BuildRequires:  python3
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(snappy)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cyrus-sasl-devel
BuildRequires:  mvn(com.google.protobuf:protobuf-java:2.5.0)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(io.github.ascopes:protobuf-maven-plugin)
BuildRequires:  mvn(org.apache.avro:avro-maven-plugin)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-guava)
BuildRequires:  mvn(org.apache.hadoop.thirdparty:hadoop-shaded-protobuf_3_25)
BuildRequires:  mvn(org.apache.hbase:hbase-client)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-assembly-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-war-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.xolstice.maven.plugins:protobuf-maven-plugin)

Requires:       java-25-openjdk-headless

%description
Apache Hadoop provides the Hadoop Distributed File System (HDFS), the YARN
resource manager, and the MapReduce processing framework. It includes command
line clients and the native compression and filesystem libraries.

%prep
%autosetup -n hadoop-%{version}-src -p1

# Use the system Protobuf 25 compiler for generated Java sources.
%pom_xpath_replace "pom:plugin[pom:groupId='org.xolstice.maven.plugins']/pom:configuration/pom:protocArtifact" \
    '<protocExecutable>${protoc.path}</protocExecutable>' hadoop-project

# The YARN CSI plugin also needs a native gRPC Java generator.
%pom_xpath_replace "pom:plugin[pom:groupId='io.github.ascopes']/pom:configuration/pom:binaryMavenPlugins" \
    '<binaryPathPlugins><binaryPathPlugin><name>protoc-gen-grpc-java</name></binaryPathPlugin></binaryPathPlugins>' \
    hadoop-yarn-project/hadoop-yarn/hadoop-yarn-csi

%build
%set_build_flags
export JAVA_HOME=%{java_home}
export PROTOBUF_HOME=%{protobuf_home}
export HADOOP_PROTOC_PATH=%{_libexecdir}/protobuf25/protoc
export PATH=%{protobuf_home}/bin:$PATH
export CMAKE_POLICY_VERSION_MINIMUM=3.5

# Use the legacy Protobuf sources shipped by upstream on both architectures.
%mvn_build -j -f -- -P'dist,native,non-x86_64,!x86_64' -Dtar \
    -Dprotobuf.compiler.version=PATH -Drequire.openssl -Drequire.snappy -Drequire.zstd

%install
%mvn_install

distribution=hadoop-dist/target/hadoop-%{version}
install -d %{buildroot}%{hadoop_home}/etc %{buildroot}%{_bindir} \
    %{buildroot}%{_sysconfdir}/hadoop
cp -a "$distribution"/{bin,include,lib,libexec,sbin,share} %{buildroot}%{hadoop_home}/
cp -a "$distribution/etc/hadoop/." %{buildroot}%{_sysconfdir}/hadoop/
ln -rs %{buildroot}%{_sysconfdir}/hadoop %{buildroot}%{hadoop_home}/etc/hadoop

find %{buildroot}%{hadoop_home} %{buildroot}%{_sysconfdir}/hadoop \
    -type f -name '*.cmd' -delete
%mvn_subst %{buildroot}%{hadoop_home}/share/hadoop

for command in hadoop hdfs mapred yarn; do
    cat > "%{buildroot}%{_bindir}/$command" <<SCRIPT
#!/bin/sh
export JAVA_HOME=\${JAVA_HOME:-%{java_home}}
exec %{hadoop_home}/bin/$command "\$@"
SCRIPT
    chmod 0755 "%{buildroot}%{_bindir}/$command"
done

%check
export JAVA_HOME=%{java_home}
distribution="$PWD/hadoop-dist/target/hadoop-%{version}"
"$distribution/bin/hadoop" version > hadoop-version.txt
grep -Fx 'Hadoop %{version}' hadoop-version.txt
test -e "$distribution/lib/native/libhadoop.so"

%files -f .mfiles
%doc README.txt
%license LICENSE.txt NOTICE.txt LICENSE-binary NOTICE-binary licenses-binary/
%config(noreplace) %{_sysconfdir}/hadoop/
%{_bindir}/hadoop
%{_bindir}/hdfs
%{_bindir}/mapred
%{_bindir}/yarn
%{hadoop_home}/

%changelog
%autochangelog
