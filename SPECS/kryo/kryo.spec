# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           kryo
Version:        5.6.2
Release:        %autorelease
Summary:        Kryo serialization framework
License:        BSD-3-Clause
URL:            https://github.com/EsotericSoftware/kryo
VCS:            git:https://github.com/EsotericSoftware/kryo.git
#!RemoteAsset:  sha256:acd9090539befa5421466ea1001dd808927af3f7d0ff12340ff518c15a9c5f4e
Source0:        %{maven_central_mirror}/com/esotericsoftware/kryo/%{version}/kryo-%{version}-sources.jar
Source1:        LICENSE
#!RemoteAsset:  sha256:fdaf83a8c51295eff3a8109473ce7b213582738f71593e16b1efa012ff1f99b5
Source2:        %{maven_central_mirror}/com/esotericsoftware/minlog/1.3.1/minlog-1.3.1-sources.jar
#!RemoteAsset:  sha256:8fc29f5069a1a43c38eb28b54f6850995734f31962813b13ac8a9b7a0624b45b
Source3:        %{maven_central_mirror}/com/esotericsoftware/reflectasm/1.11.9/reflectasm-1.11.9-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.objenesis:objenesis) = 3.4
BuildRequires:  mvn(org.ow2.asm:asm)
%description
Kryo is a fast binary serialization framework used by Apache Flink.
%prep
%autosetup -c -T
mkdir kryo-src minlog-src reflectasm-src
(cd kryo-src && unzip -q %{SOURCE0})
(cd minlog-src && unzip -q %{SOURCE2})
(cd reflectasm-src && unzip -q %{SOURCE3})
cp -p %{SOURCE1} LICENSE
# JDK 25 no longer exposes the internal direct-buffer interfaces used by the
# optional unsafe implementation.  Keep the portable ReflectASM and reflection
# field serializers; Util detects the absent unsafe class at runtime.
rm -rf kryo-src/com/esotericsoftware/kryo/unsafe
rm -f kryo-src/com/esotericsoftware/kryo/serializers/UnsafeField.java
python3 - <<'PYEOF'
import re
p = 'kryo-src/com/esotericsoftware/kryo/serializers/CachedFields.java'
s = open(p).read()
s = re.sub(r'import com\.esotericsoftware\.kryo\.serializers\.UnsafeField\.[^;]+;\n', '', s)
s = s.replace('''\t\tCachedField cachedField;
\t\tif (unsafe)
\t\t\tcachedField = newUnsafeField(field, fieldClass, genericType);
\t\telse if (accessIndex != -1) {''','''\t\tCachedField cachedField;
\t\tif (accessIndex != -1) {''')
start = s.index('\n\tprivate CachedField newUnsafeField')
end = s.index('\n\tprivate CachedField newAsmField', start)
s = s[:start] + s[end:]
open(p, 'w').write(s)
PYEOF
cat > minlog.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.esotericsoftware</groupId><artifactId>minlog</artifactId><version>1.3.1</version><packaging>jar</packaging></project>
POM
cat > reflectasm.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.esotericsoftware</groupId><artifactId>reflectasm</artifactId><version>1.11.9</version><packaging>jar</packaging><dependencies><dependency><groupId>org.ow2.asm</groupId><artifactId>asm</artifactId><version>9.9.1</version></dependency></dependencies></project>
POM
cat > kryo.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.esotericsoftware</groupId><artifactId>kryo</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>com.esotericsoftware</groupId><artifactId>reflectasm</artifactId><version>1.11.9</version></dependency><dependency><groupId>com.esotericsoftware</groupId><artifactId>minlog</artifactId><version>1.3.1</version></dependency><dependency><groupId>org.objenesis</groupId><artifactId>objenesis</artifactId><version>3.4</version></dependency></dependencies></project>
POM
%build
install -d target/minlog-classes target/reflectasm-classes target/kryo-classes
find minlog-src/com -type f -name '*.java' -print | LC_ALL=C sort > minlog-sources
javac --release 11 -encoding UTF-8 -d target/minlog-classes @minlog-sources
jar --create --file target/minlog.jar -C target/minlog-classes .
find reflectasm-src/com -type f -name '*.java' -print | LC_ALL=C sort > reflectasm-sources
javac --release 11 -encoding UTF-8 -cp /usr/share/java/objectweb-asm/asm.jar -d target/reflectasm-classes @reflectasm-sources
jar --create --file target/reflectasm.jar -C target/reflectasm-classes .
find kryo-src/com -type f -name '*.java' -print | LC_ALL=C sort > kryo-sources
javac --release 11 -encoding UTF-8 -cp target/minlog.jar:target/reflectasm.jar:/usr/share/java/objenesis/objenesis.jar:/usr/share/java/objectweb-asm/asm.jar -d target/kryo-classes @kryo-sources
jar --create --file target/kryo.jar -C target/kryo-classes .
%mvn_artifact minlog.pom target/minlog.jar
%mvn_artifact reflectasm.pom target/reflectasm.jar
%mvn_artifact kryo.pom target/kryo.jar
%install
%mvn_install
%check
jar tf target/kryo.jar | grep -Fx 'com/esotericsoftware/kryo/Kryo.class'
! jar tf target/kryo.jar | grep -q '^com/esotericsoftware/kryo/unsafe/'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
