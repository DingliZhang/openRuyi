# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           hbase-java-deps
Version:        1.0
Release:        %autorelease
Summary:        Small Java libraries required by the HBase client
License:        Apache-2.0 AND MIT
URL:            https://github.com/jruby
#!RemoteAsset:  sha256:d60bb3bf4e03a5e405f9b16f4c2625de86089d6ce4f999bcc2548dcac090ae19
Source0:        %{maven_central_mirror}/com/github/stephenc/jcip/jcip-annotations/1.0-1/jcip-annotations-1.0-1-sources.jar
#!RemoteAsset:  sha256:91c824da6e678974aeb95b9021659fd4912fa7cf3a738438aca9f42fc643d214
Source1:        %{maven_central_mirror}/org/jruby/jcodings/jcodings/1.0.58/jcodings-1.0.58-sources.jar
#!RemoteAsset:  sha256:bdd849a2fc92ddacc89a83a8bded6e3af05d20a5d1694b2582e9b0ffad6f76cb
Source2:        %{maven_central_mirror}/org/jruby/joni/joni/2.2.1/joni-2.2.1-sources.jar
Source3:        LICENSE-apache
Source4:        LICENSE-mit
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
JCIP annotations, JCodings, and Joni built from source for the HBase client.
%prep
%autosetup -c -T
install -d jcip jcodings joni
(cd jcip && unzip -q %{SOURCE0})
(cd jcodings && unzip -q %{SOURCE1})
(cd joni && unzip -q %{SOURCE2})
cp -p %{SOURCE3} LICENSE-apache.txt
cp -p %{SOURCE4} LICENSE-mit.txt
cat > jcip.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.github.stephenc.jcip</groupId><artifactId>jcip-annotations</artifactId><version>1.0-1</version><packaging>jar</packaging></project>
POM
cat > jcodings.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.jruby.jcodings</groupId><artifactId>jcodings</artifactId><version>1.0.58</version><packaging>jar</packaging></project>
POM
cat > joni.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.jruby.joni</groupId><artifactId>joni</artifactId><version>2.2.1</version><packaging>jar</packaging><dependencies><dependency><groupId>org.jruby.jcodings</groupId><artifactId>jcodings</artifactId><version>1.0.58</version></dependency></dependencies></project>
POM
%build
install -d target/jcip-classes target/jcodings-classes target/joni-classes
find jcip/net -name '*.java' | LC_ALL=C sort > target/jcip-sources
javac --release 8 -encoding UTF-8 -d target/jcip-classes @target/jcip-sources
jar --create --file target/jcip-annotations.jar -C target/jcip-classes .
find jcodings/org -name '*.java' | LC_ALL=C sort > target/jcodings-sources
javac --release 11 -encoding UTF-8 -d target/jcodings-classes @target/jcodings-sources
jar --create --file target/jcodings.jar -C target/jcodings-classes .
find joni/org/joni -name '*.java' ! -path '*/bench/*' | LC_ALL=C sort > target/joni-sources
javac --release 11 -encoding UTF-8 -cp target/jcodings-classes -d target/joni-classes @target/joni-sources
jar --create --file target/joni.jar -C target/joni-classes .
%mvn_artifact jcip.pom target/jcip-annotations.jar
%mvn_artifact jcodings.pom target/jcodings.jar
%mvn_artifact joni.pom target/joni.jar
%install
%mvn_install
%check
jar tf target/jcip-annotations.jar | grep -Fx 'net/jcip/annotations/GuardedBy.class'
jar tf target/jcodings.jar | grep -Fx 'org/jcodings/Encoding.class'
jar tf target/joni.jar | grep -Fx 'org/joni/Regex.class'
%files -f .mfiles
%license LICENSE-apache.txt LICENSE-mit.txt
%changelog
%autochangelog
