# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kxml2
Version:        2.3.0
Release:        %autorelease
Summary:        Small XML pull parser and serializer for Java
License:        MIT
URL:            https://sourceforge.net/projects/kxml/
#!RemoteAsset:  sha256:f2441575236be69a460c6a54344b6ba8b8ba03fd0bab242b989f4f0976944cd8
Source0:        https://downloads.sourceforge.net/project/kxml/kxml2/%{version}/kxml2-src-%{version}.zip
#!RemoteAsset:  sha256:31ce606f4e9518936299bb0d27c978fa61e185fd1de7c9874fe959a53e34a685
Source1:        https://maven.aliyun.com/repository/central/net/sf/kxml/kxml2/%{version}/kxml2-%{version}.pom
#!RemoteAsset:  sha256:de06be3d5601c7a1559270d405ee3bccc4788932153066f05a3d752e31385e86
Source2:        https://maven.aliyun.com/repository/central/net/sf/kxml/kxml2-min/%{version}/kxml2-min-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(xmlpull:xmlpull) >= 1.2.0
BuildRequires:  unzip

%description
kXML 2 implements the XmlPull v1 API and includes an XML serializer, the
kDOM document model, and a WBXML parser and serializer.

%package min
Summary:        Standalone minimal kXML 2 parser

%description min
The kXML parser for consumers that only need the XML pull interface.

%prep
%autosetup -c -T
unzip -q %{SOURCE0} 'src/*' 'samples/*' license.txt
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} min-pom.xml
install -d src/main/java src/main/resources
mv src/org src/main/java/
mv src/META-INF src/main/resources/
services=src/main/resources/META-INF/services
printf '%s\n' org.kxml2.io.KXmlParser > "$services/org.xmlpull.v1.XmlPullParser"
printf '%s\n' org.kxml2.io.KXmlSerializer > "$services/org.xmlpull.v1.XmlSerializer"
install -Dpm 0644 license.txt src/main/resources/META-INF/LICENSE

%pom_add_dep xmlpull:xmlpull:1.2.0
%pom_add_dep xmlpull:xmlpull:1.2.0 min-pom.xml
for descriptor in pom.xml min-pom.xml; do
    %pom_xpath_replace pom:project/pom:licenses \
        '<licenses><license><name>MIT</name><url>https://spdx.org/licenses/MIT.html</url></license></licenses>' \
        "$descriptor"
done
%mvn_package :kxml2-min min

%build -a
jar --create --file target/kxml2-min-%{version}.jar \
    -C target/classes org/kxml2/io/KXmlParser.class \
    -C target/classes META-INF/services/org.xmlpull.v1.XmlPullParser \
    -C target/classes META-INF/LICENSE
%mvn_artifact min-pom.xml target/kxml2-min-%{version}.jar

%check
classpath="target/kxml2-%{version}.jar:$(xmvn-resolve xmlpull:xmlpull:1.2.0)"
install -d target/samples
javac --release 8 -cp "$classpath" -d target/samples \
    samples/KDomRoundtrip.java samples/LongStringTest.java \
    samples/Roundtrip.java samples/WbxmlRoundtrip.java
java -cp "$classpath:target/samples" LongStringTest > target/long-string.out
test "$(grep -c 'start tag: ThisIsALongTagName' target/long-string.out)" = 6
printf '<data><value>hello</value></data>\n' > target/input.xml
java -cp "$classpath:target/samples" KDomRoundtrip target/input.xml > target/kdom.out
grep -F '<data><value>hello</value></data>' target/kdom.out
java -cp "$classpath:target/samples" WbxmlRoundtrip target/input.xml > target/wbxml.out
grep -F '<data><value>hello</value></data>' target/wbxml.out

%files -f .mfiles
%license license.txt

%files min -f .mfiles-min
%license license.txt

%changelog
%autochangelog
