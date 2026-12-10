# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           maven-shade-log4j2-transformer
Version:        2.1
Release:        %autorelease
Summary:        Maven Shade transformer for Log4j2 plugin cache files
License:        Apache-2.0
URL:            https://github.com/edwgiz/maven-shaded-log4j-transformer
VCS:            git:https://github.com/edwgiz/maven-shaded-log4j-transformer.git
#!RemoteAsset:  sha256:c1f7756491201c9116497ba5c84ccb1b13674c16223e70f9f77e0ad762aadf3d
Source0:        %{maven_central_mirror}/com/github/edwgiz/maven-shade-plugin.log4j2-cachefile-transformer/%{version}/maven-shade-plugin.log4j2-cachefile-transformer-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  unzip
%description
Transformer implementation used by Maven Shade to concatenate Log4j2 plugin
cache files when building the Beeline shaded jar.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > transformer.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.github.edwgiz</groupId><artifactId>maven-shade-plugin.log4j2-cachefile-transformer</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-api</artifactId><version>2.24.3</version></dependency><dependency><groupId>org.apache.logging.log4j</groupId><artifactId>log4j-core</artifactId><version>2.24.3</version></dependency><dependency><groupId>commons-io</groupId><artifactId>commons-io</artifactId><version>2.20.0</version></dependency></dependencies></project>
POM
%build
cp="$(xmvn-resolve org.apache.logging.log4j:log4j-api 2>/dev/null):$(xmvn-resolve org.apache.logging.log4j:log4j-core 2>/dev/null):$(xmvn-resolve commons-io:commons-io 2>/dev/null):$(xmvn-resolve org.apache.maven.plugins:maven-shade-plugin 2>/dev/null)"
install -d target/classes
find com -type f -name '*.java' | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$cp" -d target/classes @target/sources
jar --create --file target/transformer.jar -C target/classes .
%mvn_artifact transformer.pom target/transformer.jar
%install
%mvn_install
%check
jar tf target/transformer.jar | grep -Fx 'com/github/edwgiz/mavenShadePlugin/log4j2CacheTransformer/PluginsCacheFileTransformer.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
