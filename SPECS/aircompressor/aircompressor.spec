# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           aircompressor
Version:        0.27
Release:        %autorelease
Summary:        Compression algorithms for Java
License:        Apache-2.0
URL:            https://github.com/airlift/aircompressor
VCS:            git:https://github.com/airlift/aircompressor.git
#!RemoteAsset:  sha256:7f5952d138e9cff1445a961b90228680b5714145038648e02e4433490e5f078d
Source0:        https://maven.aliyun.com/repository/central/io/airlift/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source1:        https://www.apache.org/licenses/LICENSE-2.0.txt
Source2:        %{name}.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Aircompressor provides pure Java compression and decompression
implementations. This package builds the core compressor APIs used by Flink;
the optional Hadoop codec adapters are omitted.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE

%build
install -d target/classes
find io -type f -name '*.java' \
    ! -path '*/hadoop/*' \
    ! -name '*Codec.java' \
    ! -name '*Hadoop*.java' \
    -print | LC_ALL=C sort > target/sources
javac -source 8 -target 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/aircompressor.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/aircompressor.jar

%install
%mvn_install

%check
jar tf target/aircompressor.jar > contents
grep -Fx 'io/airlift/compress/zstd/ZstdCompressor.class' contents
grep -Fx 'io/airlift/compress/lzo/LzoCompressor.class' contents

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
