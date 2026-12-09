# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ssl-config-core
Version:        0.7.1
Release:        %autorelease
Summary:        Typesafe SSL configuration core library
License:        Apache-2.0
URL:            https://github.com/lightbend/ssl-config
#!RemoteAsset:  sha256:945c090191228fef70125d25e3069985c747e75b717a16f99d411f528af3376b
Source0:        https://maven.aliyun.com/repository/central/com/typesafe/ssl-config-core_2.12/%{version}/ssl-config-core_2.12-%{version}-sources.jar
Source1:        LICENSE
Source2:        ssl-config-core.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.typesafe:config) = 1.4.5
BuildRequires:  mvn(org.scala-lang:scala-compiler:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-library:2.12.21)
BuildRequires:  mvn(org.scala-lang:scala-reflect:2.12.21)
BuildRequires:  mvn(org.scala-lang.modules:scala-xml_2.12)

%description
Typesafe SSL configuration core library used by Apache Pekko streams.

The obsolete fake development keystore implementation is omitted because it depends on JDK-internal certificate APIs removed or changed by modern JDK releases. The deprecated no-op hostname verifier is retained without its JDK-internal HostnameChecker accessor.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
python3 - <<'PATCH'
import os, re
for name in ('FakeKeyStore.scala', 'FakeChainedKeyStore.scala'):
    path = 'com/typesafe/sslconfig/ssl/' + name
    if os.path.exists(path):
        os.unlink(path)
path = 'com/typesafe/sslconfig/ssl/DefaultHostnameVerifier.scala'
s = open(path).read()
s = s.replace('import sun.security.util.HostnameChecker\n', '')
s = re.sub(r'\n  def hostnameChecker: HostnameChecker = \{.*?\n  \}\n', '\n', s, flags=re.S)
open(path, 'w').write(s)
PATCH

%build
scala_library=$(xmvn-resolve org.scala-lang:scala-library:2.12.21)
scala_reflect=$(xmvn-resolve org.scala-lang:scala-reflect:2.12.21)
scala_compiler=$(xmvn-resolve org.scala-lang:scala-compiler:2.12.21)
scala_xml=$(xmvn-resolve org.scala-lang.modules:scala-xml_2.12)
config_jar=$(xmvn-resolve com.typesafe:config:1.4.5)
install -d target/classes
find com -type f -name '*.scala' -print | LC_ALL=C sort > target/sources
java -Xmx2g -cp "$scala_compiler:$scala_library:$scala_reflect:$scala_xml" scala.tools.nsc.Main \
    -release:11 -classpath "$scala_library:$config_jar" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.scala' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/ssl-config-core.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/ssl-config-core.jar

%install
%mvn_install

%check
jar tf target/ssl-config-core.jar | grep -Fx 'com/typesafe/sslconfig/ssl/SSLConfigFactory.class'
jar tf target/ssl-config-core.jar | grep -Fx 'reference.conf'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
