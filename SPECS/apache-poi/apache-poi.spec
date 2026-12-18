# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag REL_5_5_1

Name:           apache-poi
Version:        5.5.1
Release:        %autorelease
Summary:        Java libraries for Microsoft Office file formats
License:        Apache-2.0 AND MIT
URL:            https://poi.apache.org/
VCS:            git:https://github.com/apache/poi.git
#!RemoteAsset:  sha256:4191b96ec2716ed64689724d768617badc0f3b13f43db71f246a76ec09d16089
Source0:        https://codeload.github.com/apache/poi/tar.gz/refs/tags/%{tag}#/poi-%{version}.tar.gz
#!RemoteAsset:  sha256:9dd23488a3eecd2cc0837a75e9e96bbdfece8591ce1322a56a53b7c997283263
Source1:        https://maven.aliyun.com/repository/central/org/apache/poi/poi/%{version}/poi-%{version}.pom
#!RemoteAsset:  sha256:9920669f5d85fac2273467b9c1e8b0e2693b1b2a7ea481c0000a458d7788aca1
Source2:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-ooxml-full/%{version}/poi-ooxml-full-%{version}.pom
#!RemoteAsset:  sha256:76027b2395bde823e6d539f6e0284b762d60c2a8f2712cc788ba4dd48f56376c
Source3:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-ooxml/%{version}/poi-ooxml-%{version}.pom
#!RemoteAsset:  sha256:9d20781df09a4832f0ddcbd87f18791ae2f5456f714affd9a8a6b2eb3176be65
Source4:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-scratchpad/%{version}/poi-scratchpad-%{version}.pom
#!RemoteAsset:  sha256:e7ede69650e474f54e38bf393362ed97a94670d8094ee787d8d2a6b1ddf9317f
Source5:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-excelant/%{version}/poi-excelant-%{version}.pom
#!RemoteAsset:  sha256:7da042173e27dd189ab898be08b8746e65c9e2df17c6fff892bc3bf1fc5f56b0
Source6:        https://maven.aliyun.com/repository/central/org/apache/poi/poi-examples/%{version}/poi-examples-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.github.virtuald:curvesapi)
BuildRequires:  mvn(com.zaxxer:SparseBitSet)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(de.rototor.pdfbox:graphics2d)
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
    poi-ooxml/src/main/java9/module-info.java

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
    javac -J-Xmx3g --release 11 -encoding UTF-8 -cp "$modules:$dom:$classes" \
        -d "$classes" @"$part/sources"
    if test -d "$src/resources"; then
        cp -a "$src/resources/." "$classes/"
    fi
    cp -p legal/LICENSE legal/NOTICE "$classes/META-INF/"
    name=$(sed -n 's/^\(open \)\?module \([^ ]*\) .*/\2/p' "$src/java9/module-info.java")
    javac --release 11 --patch-module "$name=$classes" --module-path "$modules" \
        -d "$classes" "$src/java9/module-info.java"
    jar --create --file "$part.jar" --module-version %{version} -C "$classes" .
    modules="$modules:$PWD/$part.jar"
    %mvn_artifact -DrequiresJava=11 "$part/pom.xml" "$part.jar"
done

%files -f .mfiles
%doc README.rst
%license legal/LICENSE legal/NOTICE

%files excelant -f .mfiles-excelant
%license legal/LICENSE legal/NOTICE

%files examples -f .mfiles-examples
%license legal/LICENSE legal/NOTICE

%changelog
%autochangelog
