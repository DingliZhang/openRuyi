# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           kxml2
Version:        2.5.0
Release:        %autorelease
Summary:        Small XML pull parser and serializer for Java
License:        MIT
URL:            https://github.com/kobjects/kxml2
VCS:            git:https://github.com/kobjects/kxml2.git
#!RemoteAsset:  sha256:aaa4352720858df36885770720565b6d14b9a3f5098e370461c3e2813c427621
Source0:        https://codeload.github.com/kobjects/kxml2/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=9
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(xmlpull:xmlpull) >= 1.2.0

%description
kXML 2 implements the XmlPull v1 API and includes an XML serializer, the
kDOM document model, and a WBXML parser and serializer.

%package min
Summary:        Standalone minimal kXML 2 parser

%description min
The kXML parser for consumers that only need the XML pull interface.

%prep
%autosetup
# Use the module name provided by XML Pull 1.2 and expose both services.
sed -i '/requires org.xmlpull;/c\    requires org.xmlpull.v1;\n    provides org.xmlpull.v1.XmlPullParser with org.kxml2.io.KXmlParser;\n    provides org.xmlpull.v1.XmlSerializer with org.kxml2.io.KXmlSerializer;' src/main/java/module-info.java
services=src/main/resources/META-INF/services
printf '%s\n' org.kxml2.io.KXmlParser > "$services/org.xmlpull.v1.XmlPullParser"
printf '%s\n' org.kxml2.io.KXmlSerializer > "$services/org.xmlpull.v1.XmlSerializer"
install -Dpm 0644 license.txt src/main/resources/META-INF/LICENSE

# Recreate the Gradle coordinates and preserve the older Maven aliases.
cat > pom.xml <<'POM'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.github.stefanhaustein</groupId>
  <artifactId>kxml2</artifactId>
  <version>%{version}</version>
  <licenses><license><name>MIT</name></license></licenses>
</project>
POM
%pom_add_dep xmlpull:xmlpull
sed -e 's/com.github.stefanhaustein/net.sf.kxml/' -e 's/>kxml2</>kxml2-min</' pom.xml > min-pom.xml
%mvn_alias com.github.stefanhaustein:kxml2 net.sf.kxml:kxml2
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
javac --release 9 -cp "$classpath" -d target/samples \
    samples/LongStringTest.java
java -cp "$classpath:target/samples" LongStringTest > target/long-string.out
test "$(grep -c 'start tag: ThisIsALongTagName' target/long-string.out)" = 6

%files -f .mfiles
%doc readme.md
%license license.txt

%files min -f .mfiles-min
%license license.txt

%changelog
%autochangelog
