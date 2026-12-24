# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag REL_6_0_1

Name:           apache-poi
Version:        6.0.1
Release:        %autorelease
Summary:        Java libraries for Microsoft Office file formats
License:        Apache-2.0 AND MIT
URL:            https://poi.apache.org/
VCS:            git:https://github.com/apache/poi.git
#!RemoteAsset:  sha256:74ce9b51f1b3ddc9a117ec347c9dff485ce390f0a1e1386e0f265db1249a7a7d
Source0:        https://codeload.github.com/apache/poi/tar.gz/refs/tags/%{tag}#/poi-%{version}.tar.gz
#!RemoteAsset:  sha256:79a97ec3633c379259994ad7b24ebd3d4f307d13d038ee49948e2156b5031340
Source1:        https://maven.aliyun.com/repository/central/org/apache/poi/poi/%{version}/poi-%{version}.pom
#!RemoteAsset:  sha256:73fdb7a689d6780daa2c7a65b9dcc1ed0cb815d34d11fd3fda223c36c46ed4d1
Source2:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-ooxml-full/%{version}/poi-ooxml-full-%{version}.pom
#!RemoteAsset:  sha256:0e247133bbdeea4956ece53337e0a4558d73b841e04821ef26d1647ad795de8d
Source3:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-ooxml/%{version}/poi-ooxml-%{version}.pom
#!RemoteAsset:  sha256:6c24706d19232099a9b448b924fe4fee4f2b54102cbafd0216587c4a736199de
Source4:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-scratchpad/%{version}/poi-scratchpad-%{version}.pom
#!RemoteAsset:  sha256:a5ba3d52204d90c55df9d244d11e1fa5943cfb84abd82393896b3b15743c2b83
Source5:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-excelant/%{version}/poi-excelant-%{version}.pom
#!RemoteAsset:  sha256:1f3d6fd848aaffd3c6f2e9b2e34ba2834047c3a4a7e9b415085c27f8faf9f4e9
Source6:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-examples/%{version}/poi-examples-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.github.virtuald:curvesapi)
BuildRequires:  mvn(com.zaxxer:SparseBitSet)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(de.rototor.pdfbox:graphics2d)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.commons:commons-collections4)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.commons:commons-math3)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-bom:pom:)
BuildRequires:  mvn(org.apache.pdfbox:fontbox)
BuildRequires:  mvn(org.apache.pdfbox:pdfbox)
BuildRequires:  mvn(org.apache.santuario:xmlsec)
BuildRequires:  mvn(org.apache.xmlbeans:xmlbeans)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-anim)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-awt-util)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-bridge)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-codec)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-constants)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-css)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-dom)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-ext)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-gvt)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-i18n)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-parser)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-script)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-svg-dom)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-svggen)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-svgrasterizer)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-transcoder)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-util)
BuildRequires:  mvn(org.apache.xmlgraphics:batik-xml)
BuildRequires:  mvn(org.apache.xmlgraphics:xmlgraphics-commons)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires:  mvn(xml-apis:xml-apis-ext)

%description
Apache POI reads and writes binary Microsoft Office documents and Office
Open XML documents. The libraries include spreadsheet, presentation,
word processing and diagram support and the complete OOXML schemas.

%package excelant
Summary:        Ant tasks for working with Excel spreadsheets

%description excelant
ExcelAnt runs spreadsheet calculations and checks cell values in Ant
builds using Apache POI.

%package examples
Summary:        Examples of Apache POI document processing

%description examples
Java examples of reading, creating and editing Office documents through
the Apache POI libraries.

%prep
%autosetup -n poi-%{tag}
cp -p %{SOURCE1} poi/pom.xml
cp -p %{SOURCE2} poi-ooxml-full/pom.xml
cp -p %{SOURCE3} poi-ooxml/pom.xml
cp -p %{SOURCE4} poi-scratchpad/pom.xml
cp -p %{SOURCE5} poi-excelant/pom.xml
cp -p %{SOURCE6} poi-examples/pom.xml

# Build the full ECMA-376 schema set once for all OOXML consumers.
%pom_change_dep :poi-ooxml-lite org.apache.poi:poi-ooxml-full:%{version} poi-ooxml
%mvn_alias org.apache.poi:poi-ooxml-full org.apache.poi:poi-ooxml-lite
%mvn_package :poi-excelant excelant
%mvn_package :poi-examples examples

sed 's/@VERSION@/%{version}/g' poi/src/main/version/Version.java.template > poi/src/main/java/org/apache/poi/Version.java
# The Visio spline renderer uses the curves API on the module path too.
sed -i '/^module org.apache.poi.ooxml {/a\    requires com.github.virtuald.curvesapi;' \
    poi-ooxml/src/main/jpms/module-info.java

%build
# Follow the copy_xsds and generate_beans tasks using the system compiler.
input=poi-ooxml-full/src/main/xmlschema/org/apache/poi
mkdir -p schemas poi-ooxml-full/{src/main/java,classes}
cp -p "$input"/xdgf/*.xsd "$input"/poifs/crypt/signatureInfo.xsd \
    "$input"/schemas/*.{xsd,xsdconfig} schemas/
unzip -q "$input"/schemas/OfficeOpenXML-XMLSchema-Transitional.zip -d schemas
unzip -q "$input"/schemas/OpenPackagingConventions-XMLSchema.zip \
    opc-digSig.xsd opc-relationships.xsd -d schemas
compiler=$(xmvn-resolve -c org.apache.xmlbeans:xmlbeans org.apache.logging.log4j:log4j-api)
java -Xmx2g -cp "$compiler" org.apache.xmlbeans.impl.tool.SchemaCompiler \
    -name ooxml -srconly -src poi-ooxml-full/src/main/java -d poi-ooxml-full/classes \
    -repackage org.apache.xmlbeans.metadata:org.apache.poi.schemas.ooxml schemas

modules=$(xmvn-resolve -c com.github.virtuald:curvesapi com.zaxxer:SparseBitSet \
    commons-codec:commons-codec commons-io:commons-io de.rototor.pdfbox:graphics2d \
    jakarta.activation:jakarta.activation-api:2 jakarta.xml.bind:jakarta.xml.bind-api:4 \
    org.apache.ant:ant org.apache.commons:commons-{collections4,compress,math3} \
    org.apache.logging.log4j:log4j-api org.apache.pdfbox:{fontbox,pdfbox} \
    org.apache.santuario:xmlsec org.apache.xmlbeans:xmlbeans \
    org.apache.xmlgraphics:xmlgraphics-commons \
    org.apache.xmlgraphics:batik-{anim,awt-util,bridge,codec,constants,css,dom,ext,gvt} \
    org.apache.xmlgraphics:batik-{i18n,parser,script,svg-dom,svggen,svgrasterizer,transcoder,util,xml} \
    org.bouncycastle:{bcpkix,bcprov,bcutil}-jdk18on)
# XML Commons includes standard XML interfaces also supplied by the JDK.
dom=$(xmvn-resolve xml-apis:xml-apis-ext)
for part in poi poi-ooxml-full poi-ooxml poi-scratchpad poi-excelant poi-examples; do
    src=$part/src/main
    classes=$part/classes
    mkdir -p "$classes/META-INF"
    find "$src/java" -name '*.java' | LC_ALL=C sort > "$part/sources"
    javac -J-Xmx3g --release 17 -encoding UTF-8 -cp "$modules:$dom:$classes" \
        -d "$classes" @"$part/sources"
    if test -d "$src/resources"; then
        cp -a "$src/resources/." "$classes/"
    fi
    cp -p legal/LICENSE legal/NOTICE "$classes/META-INF/"
    name=$(sed -n 's/^\(open \)\?module \([^ ]*\) .*/\2/p' "$src/jpms/module-info.java")
    javac --release 17 --patch-module "$name=$classes" --module-path "$modules" \
        -d "$classes" "$src/jpms/module-info.java"
    jar --create --file "$part.jar" --module-version %{version} -C "$classes" .
    modules="$modules:$PWD/$part.jar"
    %mvn_artifact -DrequiresJava=17 "$part/pom.xml" "$part.jar"
done

%files -f .mfiles
%doc README.md
%license legal/LICENSE legal/NOTICE

%files excelant -f .mfiles-excelant
%license legal/LICENSE legal/NOTICE

%files examples -f .mfiles-examples
%license legal/LICENSE legal/NOTICE

%changelog
%autochangelog
