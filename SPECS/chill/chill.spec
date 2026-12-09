# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
%global scala_version 2.13.18
Name:           chill
Version:        0.10.0
Release:        %autorelease
Summary:        Scala Kryo serialization helpers from Twitter Chill
License:        Apache-2.0
URL:            https://github.com/twitter/chill
VCS:            git:https://github.com/twitter/chill.git
#!RemoteAsset:  sha256:e32760780621d6c423300a807d4277e0c517224bfaa130a545c2cba88a4b0f76
Source0:        %{maven_central_mirror}/com/twitter/chill_2.13/%{version}/chill_2.13-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.esotericsoftware:kryo-shaded) = 4.0.3
BuildRequires:  mvn(com.twitter:chill-java) = %{version}
BuildRequires:  mvn(org.apache.xbean:xbean-asm9-shaded) = 4.28
BuildRequires:  mvn(org.objenesis:objenesis) = 3.4
BuildRequires:  mvn(org.scala-lang:scala-compiler:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-library:%{scala_version})
BuildRequires:  mvn(org.scala-lang:scala-reflect:%{scala_version})
%description
Chill provides Scala Kryo serializers, closure cleaning, and registration
helpers used by Apache Spark.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
# Chill's ASM use is source-compatible with the ASM 9 relocation for the
# visitor surface used by ClosureCleaner.
find com -type f -name '*.scala' -exec sed -i 's/org\.apache\.xbean\.asm7/org.apache.xbean.asm9/g' {} +
python3 - <<'PYEOF'
p = 'com/twitter/chill/ClosureCleaner.scala'
s = open(p).read()
old = """sun.reflect.ReflectionFactory.getReflectionFactory
      .newConstructorForSerialization(cls, objectCtor)
      .newInstance()
      .asInstanceOf[AnyRef]"""
new = 'new org.objenesis.ObjenesisStd().newInstance(cls).asInstanceOf[AnyRef]'
if old not in s:
    raise SystemExit('ReflectionFactory instantiation not found')
s = s.replace(old, new)
s = s.replace('    val objectCtor = classOf[_root_.java.lang.Object].getDeclaredConstructor()\n\n', '')
open(p, 'w').write(s)
PYEOF
cat > chill_2.13.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.twitter</groupId><artifactId>chill_2.13</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.scala-lang</groupId><artifactId>scala-library</artifactId><version>%{scala_version}</version></dependency><dependency><groupId>com.twitter</groupId><artifactId>chill-java</artifactId><version>%{version}</version></dependency><dependency><groupId>com.esotericsoftware</groupId><artifactId>kryo-shaded</artifactId><version>4.0.3</version></dependency><dependency><groupId>org.objenesis</groupId><artifactId>objenesis</artifactId><version>3.4</version></dependency></dependencies></project>
POM
%build
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:%{scala_version})
scala_library=$(xmvn-resolve org.scala-lang:scala-library:%{scala_version})
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:%{scala_version})
kryo=$(xmvn-resolve com.esotericsoftware:kryo-shaded:4.0.3)
chilljava=$(xmvn-resolve com.twitter:chill-java:%{version})
xbean=$(xmvn-resolve org.apache.xbean:xbean-asm9-shaded:4.28)
objenesis=$(xmvn-resolve org.objenesis:objenesis:3.4)
classpath="$scala_library:$scala_reflect:$kryo:$chilljava:$xbean:$objenesis"
install -d target/classes
find com -type f -name '*.scala' -print | LC_ALL=C sort > sources
java -Xmx2g -cp "$scala_compiler:$scala_library:$scala_reflect" scala.tools.nsc.Main \
    -release:8 -classpath "$classpath" -d target/classes @sources
cp -a META-INF target/classes/ 2>/dev/null || true
jar --create --file target/chill_2.13.jar -C target/classes .
%mvn_artifact chill_2.13.pom target/chill_2.13.jar
%install
%mvn_install
%check
jar tf target/chill_2.13.jar | grep -Fx 'com/twitter/chill/ScalaKryoInstantiator.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
