# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           compress-lzf
Version:        1.1.2
Release:        %autorelease
Summary:        LZF compression library for Java
License:        Apache-2.0
URL:            https://github.com/ning/compress
VCS:            git:https://github.com/ning/compress.git
#!RemoteAsset:  sha256:45d39e750e10ee8783f5cc9b2dfe9e58598cd02b7d1d76c8481ecc94e20a5dd6
Source0:        %{maven_central_mirror}/com/ning/compress-lzf/%{version}/compress-lzf-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Java implementation of the LZF compression format. JDK 25 no longer provides
sun.misc.Unsafe, so this build uses the portable encoder and decoder paths.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -f com/ning/compress/lzf/impl/UnsafeChunk*.java
python3 - <<'PYEOF'
import re
p='com/ning/compress/lzf/util/ChunkDecoderFactory.java'
s=open(p).read().replace('import com.ning.compress.lzf.impl.UnsafeChunkDecoder;\n','')
s=re.sub(r'(?ms)    static \{.*?_instance = new ChunkDecoderFactory\(impl\);\n    \}','    static {\n        _instance = new ChunkDecoderFactory(VanillaChunkDecoder.class);\n    }',s,count=1)
open(p,'w').write(s)
p='com/ning/compress/lzf/util/ChunkEncoderFactory.java'
s=open(p).read().replace('import com.ning.compress.lzf.impl.UnsafeChunkEncoders;\n','')
s=s.replace('UnsafeChunkEncoders.createNonAllocatingEncoder','VanillaChunkEncoder.nonAllocatingEncoder')
s=s.replace('UnsafeChunkEncoders.createEncoder','new VanillaChunkEncoder')
open(p,'w').write(s)
PYEOF
cat > compress-lzf.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.ning</groupId><artifactId>compress-lzf</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find com -name '*.java' | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d target/classes @sources
jar --create --file target/compress-lzf.jar -C target/classes .
%mvn_artifact compress-lzf.pom target/compress-lzf.jar
%install
%mvn_install
%check
jar tf target/compress-lzf.jar | grep -Fx 'com/ning/compress/lzf/LZFInputStream.class'
! jar tf target/compress-lzf.jar | grep UnsafeChunk
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
