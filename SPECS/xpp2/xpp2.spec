# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xpp2
Version:        2.1.10
Release:        %autorelease
Summary:        XML Pull Parser for the org.gjt.xpp API
License:        xpp
URL:            https://packages.debian.org/source/sid/libxpp2-java
# VCS: No VCS link available
#!RemoteAsset:  sha256:0cca242525422e1fb3b122bc841669c29fe615e4ec4d2c0058453387980613dd
Source0:        https://deb.debian.org/debian/pool/main/libx/libxpp2-java/libxpp2-java_%{version}.orig.tar.gz
#!RemoteAsset:  sha256:e7d08d7b96d443d1b9fa9c009c0e4e780ab18bbc78fdb3fbf2d593dcf7827029
Source1:        https://maven.aliyun.com/repository/central/pull-parser/pull-parser/%{version}/pull-parser-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)

%description
XPP2 provides the org.gjt.xpp streaming parser, XML node and formatting
APIs and SAX and JAXP drivers for applications using the original parser.

%prep
%autosetup -n PullParser%{version}
cp -p %{SOURCE1} pom.xml
%pom_add_dep junit:junit:any:test
# Follow the upstream PullParser target. The JDK provides SAX and JAXP.
mkdir -p src/main/java src/main/resources src/test
for component in intf impl/{factory,tag,pullparser,node,format} drivers/{sax2,jaxp11}; do
    cp -pr src/java/$component/org src/main/java/
done
cp -pr src/java/impl/factory/META-INF src/main/resources/
cp -pr src/java/drivers/jaxp11/META-INF src/main/resources/
cp -pr src/java/tests src/test/java
# The original implementation predates the enum keyword.
sed -i 's/\benum\b/childrenEnum/g' src/main/java/org/gjt/xpp/impl/node/Node.java src/test/java/node/NodeTest.java
%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <includes><include>**/AllTests.java</include></includes>
  </configuration>'

%files -f .mfiles
%doc README.html doc/ABOUT.txt
%license LICENSE.txt

%changelog
%autochangelog
