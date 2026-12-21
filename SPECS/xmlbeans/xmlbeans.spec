# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1

Name:           xmlbeans
Version:        5.4.1
Release:        %autorelease
Summary:        Java bindings and compiler for XML Schema
License:        Apache-2.0
URL:            https://xmlbeans.apache.org/
VCS:            git:https://github.com/apache/poi-xmlbeans.git
%global tag REL_5_4_1
#!RemoteAsset:  sha256:0be98a945b1cfe84b0265038c4af4924470248d398e321e14515d2ff7249de1b
Source0:        https://codeload.github.com/apache/poi-xmlbeans/tar.gz/refs/tags/%{tag}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Upstream uses the previous SchemaCompiler to generate its initial bindings.
#!RemoteAsset:  sha256:eff1746a43780845d625a3ceb137976d4665d01a71209507dc383c6f43ab288a
Source1:        https://maven.aliyun.com/repository/central/org/apache/xmlbeans/xmlbeans/5.2.1/xmlbeans-5.2.1.jar
%endif
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -f

# Build XPath and XQuery against the distribution Saxon-HE.
Patch2000:      2000-use-saxon-10-apis.patch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.javaparser:javaparser-core)
BuildRequires:  mvn(com.github.javaparser:javaparser-symbol-solver-core)
BuildRequires:  mvn(net.sf.saxon:Saxon-HE)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-api)
BuildRequires:  mvn(org.apache.logging.log4j:log4j-core)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
%if %{without bootstrap}
BuildRequires:  mvn(org.apache.xmlbeans:xmlbeans)
%endif

%description
Apache XMLBeans generates Java interfaces and implementations for XML
schemas. It also supplies runtime support for processing and validating
XML documents, including XPath and XQuery integration.

%prep
%autosetup -n poi-xmlbeans-%{tag} -N
sed -i 's/\r$//' src/main/java/org/apache/xmlbeans/impl/xpath/saxon/SaxonX{Path,Query}.java
%autopatch -p1
# Select the upstream resolver for the standard Java XML catalog API.
cp -p src/main/java9/org/apache/xmlbeans/impl/tool/MavenPluginResolver.java \
    src/main/java/org/apache/xmlbeans/impl/tool/
sed -i 's/@VERSION@/%{version}/g' src/main/maven/{plugin.xml,org.apache.xmlbeans/xmlbeans/pom.xml}

%build
modules=$(xmvn-resolve -c com.github.javaparser:javaparser-core net.sf.saxon:Saxon-HE \
    org.apache.ant:ant org.apache.logging.log4j:log4j-api)
plugins=$(xmvn-resolve -c com.github.javaparser:javaparser-symbol-solver-core \
    org.apache.logging.log4j:log4j-core org.apache.maven:maven-artifact \
    org.apache.maven:maven-core org.apache.maven:maven-model org.apache.maven:maven-plugin-api \
    org.apache.maven.plugin-tools:maven-plugin-annotations)
%if %{with bootstrap}
seed=%{SOURCE1}
%else
seed=$(xmvn-resolve org.apache.xmlbeans:xmlbeans)
%endif

# Mirror bootstrapMigrate and base_SchemaGen. The seed compiler never
# appears on the javac class path or in the installed library.
compile_xmlbeans() {
    local out=$1 compiler=$2
    mkdir -p "$out/sources" "$out/classes"
    for input in xml:sXMLLANG xsd:sXMLSCHEMA config:sXMLCONFIG tools:sXMLTOOLS; do
        java -ea -cp "$compiler:$modules:$plugins" org.apache.xmlbeans.impl.tool.SchemaCompiler \
            -name "${input#*:}" -quiet -srconly -noann -d "$out/classes" \
            -src "$out/sources" "src/main/schema/${input%:*}"
    done
    find src/main/java "$out/sources" -name '*.java' | LC_ALL=C sort > "$out/files"
    javac --release 11 -encoding UTF-8 -cp "$modules:$plugins" -d "$out/classes" @"$out/files"
    cp -a src/main/resources/. "$out/classes/"
}
compile_xmlbeans bootstrap "$seed"
compile_xmlbeans target bootstrap/classes
javac --release 11 --patch-module org.apache.xmlbeans=target/classes \
    --module-path "$modules" -d target/classes src/main/java9/module-info.java
mkdir -p target/classes/META-INF
cp -a src/main/maven target/classes/META-INF/
cp -p LICENSE.txt NOTICE.txt target/classes/META-INF/
cat > target/manifest.mf <<EOF
Manifest-Version: 1.0

Name: org/apache/xmlbeans/
Specification-Title: Apache XmlBeans
Specification-Version: %{version}
Specification-Vendor: The Apache Software Foundation
Implementation-Title: Apache XmlBeans
Implementation-Version: %{version}
Implementation-Vendor: org.apache.xmlbeans
EOF
jar --create --file target/%{name}.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact -DrequiresJava=11 src/main/maven/org.apache.xmlbeans/xmlbeans/pom.xml target/%{name}.jar

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
