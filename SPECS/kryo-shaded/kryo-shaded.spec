# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           kryo-shaded
Version:        4.0.3
Release:        %autorelease
Summary:        Kryo serialization library with shaded dependencies
License:        BSD-3-Clause
URL:            https://github.com/EsotericSoftware/kryo
VCS:            git:https://github.com/EsotericSoftware/kryo.git
#!RemoteAsset:  sha256:66ba1c1ad055f4c7c71f424483fcc2b7621d6842c2f6e78f95add50916ecf758
Source0:        %{maven_central_mirror}/com/esotericsoftware/kryo-shaded/%{version}/kryo-shaded-%{version}-sources.jar
Source1:        LICENSE
#!RemoteAsset:  sha256:99872e1e68874771d77bf3131620bf656b541fa993d3f6e9d29b9f03ae423d17
Source2:        %{maven_central_mirror}/com/esotericsoftware/minlog/1.3.0/minlog-1.3.0-sources.jar
#!RemoteAsset:  sha256:8fc29f5069a1a43c38eb28b54f6850995734f31962813b13ac8a9b7a0624b45b
Source3:        %{maven_central_mirror}/com/esotericsoftware/reflectasm/1.11.9/reflectasm-1.11.9-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.objenesis:objenesis) = 3.4
BuildRequires:  mvn(org.ow2.asm:asm)
%description
Kryo is a fast binary serialization framework. This package builds the
kryo-shaded artifact used by Apache Spark.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
mkdir minlog-src reflectasm-src
(cd minlog-src && unzip -q %{SOURCE2})
(cd reflectasm-src && unzip -q %{SOURCE3})
cp -a minlog-src/com/esotericsoftware/minlog com/esotericsoftware/
cp -a reflectasm-src/com/esotericsoftware/reflectasm com/esotericsoftware/
cp -p %{SOURCE1} LICENSE
# JDK 25 removed the sun.misc.Cleaner compile-time type. Invoke the cleaner
# reflectively so the optional direct-buffer cleanup still works when the
# runtime exposes it.
sed -i \
    -e '/import sun\.misc\.Cleaner;/d' \
    -e 's|if (cleaner != null) ((Cleaner)cleaner)\.clean();|if (cleaner != null) { try { cleaner.getClass().getMethod("clean").invoke(cleaner); } catch (Exception ignored) { } }|' \
    com/esotericsoftware/kryo/util/UnsafeUtil.java
cat > kryo-shaded.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.esotericsoftware</groupId><artifactId>kryo-shaded</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.objenesis</groupId><artifactId>objenesis</artifactId><version>3.4</version></dependency></dependencies></project>
POM
%build
install -d target/classes
find com -type f -name '*.java' -print | LC_ALL=C sort > sources
javac -source 8 -target 8 -XDignore.symbol.file -encoding UTF-8 -cp /usr/share/java/objenesis/objenesis.jar:/usr/share/java/objectweb-asm/asm.jar -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/kryo-shaded.jar -C target/classes .
%mvn_artifact kryo-shaded.pom target/kryo-shaded.jar
%install
%mvn_install
%check
jar tf target/kryo-shaded.jar | grep -Fx 'com/esotericsoftware/kryo/Kryo.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
