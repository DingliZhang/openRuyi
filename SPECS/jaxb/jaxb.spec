# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%if %{defined buildsystem_maven_generate_buildrequires}
%undefine buildsystem_maven_conf
%undefine buildsystem_maven_generate_buildrequires
%undefine buildsystem_maven_build
%undefine buildsystem_maven_install
%endif
%global jpb_env XDG_DATA_DIRS="$PWD/target/data"

%global jakarta_version 4.0.10
%global istack_version 3.0.12
%global jakarta_istack_version 4.1.3

Name:           jaxb
Version:        2.3.9
Release:        %autorelease
Summary:        Java XML Binding reference runtime and typed XML writer
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-ri
VCS:            git:https://github.com/eclipse-ee4j/jaxb-ri.git
#!RemoteAsset:  sha256:b62ef7cb32b91acb19d7ac6bd30dda2abef90cecedf8392cf23f4465bd7429d0
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-ri/tar.gz/refs/tags/%{version}-RI#/jaxb-ri-%{version}-RI.tar.gz
#!RemoteAsset:  sha256:536908c5d0201d3aed3c92b843d18b8afc805e01df8e9212f6ab7ee2e7a823ab
Source1:        https://codeload.github.com/eclipse-ee4j/jaxb-ri/tar.gz/refs/tags/%{jakarta_version}-RI#/jaxb-ri-%{jakarta_version}-RI.tar.gz
#!RemoteAsset:  sha256:cc7b8c2e0322db3a460e9fb14413a185fbd203ed5735462ef481fa9876104f55
Source2:        https://codeload.github.com/eclipse-ee4j/jaxb-istack-commons/tar.gz/refs/tags/%{istack_version}#/jaxb-istack-commons-%{istack_version}.tar.gz
#!RemoteAsset:  sha256:bd7ac4448aa8b83408f7b14dbaa84c1e87c8fcc42fa2c76ba7edbb5facf083a2
Source3:        https://codeload.github.com/eclipse-ee4j/jaxb-istack-commons/tar.gz/refs/tags/%{jakarta_istack_version}#/jaxb-istack-commons-%{jakarta_istack_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -DskipSBOM -Dproject.build.sourceEncoding=UTF-8 -pl javax/jaxb-ri/runtime/impl,jakarta/jaxb-ri/runtime/impl -am

BuildRequires:  maven-local
BuildRequires:  javapackages-bootstrap
BuildRequires:  libxml2
BuildRequires:  mvn(com.github.relaxng:relaxngDatatype)
BuildRequires:  mvn(com.sun.activation:jakarta.activation)
BuildRequires:  mvn(com.sun.xml.fastinfoset:FastInfoset)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(net.java.dev.msv:xsdlib)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.ant:ant-junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-failsafe-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.angus:angus-activation)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.6)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:2.0.6)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex:2)

%description
The JAXB 2 reference runtime marshals Java objects to XML and unmarshals
XML documents using the javax.xml.bind API. It includes the TXW2 typed
XML writer.

%global javax_version %{version}
%package -n jakarta-xml-bind
Version:        %{jakarta_version}
Summary:        Jakarta XML Binding reference implementation

%description -n jakarta-xml-bind
The Jakarta XML Binding runtime and core support for XML serialization
and the typed XML writer for the jakarta.xml.bind namespace.

%package -n istack-commons
Version:        %{istack_version}
Summary:        Common runtime utilities for JAXB and JAX-WS

%description -n istack-commons
Shared annotations, localization, logging and XML utilities for JAXB 2.

%package -n jakarta-istack-commons
Version:        %{jakarta_istack_version}
Summary:        Common runtime utilities for Jakarta XML Binding

%description -n jakarta-istack-commons
Shared annotations, localization, logging and XML utilities for JAXB 4.

%package -n istack-commons-maven-plugin
Version:        %{jakarta_istack_version}
Summary:        Maven plugin for generating JAXB annotations and resources

%description -n istack-commons-maven-plugin
The iStack plugin generates annotation wrappers, resource accessors
and service descriptors from project inputs.

%package codemodel
Version:        %{jakarta_version}
Summary:        Java code generation library for XML Binding

%description codemodel
CodeModel is a Java source code model and generator used by iStack and
the JAXB reference implementation.

%package tools
Version:        %{jakarta_version}
Summary:        Schema parsers and typed XML writer compiler

%description tools
Parsers for Relax NG and XML Schema and the compiler that generates
Java interfaces for the typed XML writer.

%prep
%autosetup -c -a 1
tar -xf %{SOURCE2}
tar -xf %{SOURCE3}
mv jaxb-ri-%{javax_version}-RI javax
mv jaxb-ri-%{jakarta_version}-RI jakarta
mv jaxb-istack-commons-%{istack_version} old
mv jaxb-istack-commons-%{jakarta_istack_version} current

# XMLUnit tests need JAXB. JavaParser builds via Parsson, the Maven
# Assembly Plugin, Modello and XMLUnit. Use only the two test libraries
# from bootstrap metadata, leaving Maven and its plugins on maven-local.
mkdir -p target/data/xmvn target/cycle-deps
{
    echo '<metadata><artifacts>'
    xmllint --xpath '/metadata/artifacts/artifact[
        (groupId="org.xmlunit" and artifactId="xmlunit-core") or
        (groupId="com.github.javaparser" and artifactId="javaparser-core")]' \
        %{_datadir}/javapackages-bootstrap/maven-metadata/javapackages-bootstrap.xml
    echo '</artifacts></metadata>'
} > target/cycle-deps/cycle.xml
sed "s@%{_datadir}/javapackages-bootstrap/maven-metadata@$PWD/target/cycle-deps@" \
    %{_datadir}/xmvn/configuration.xml > target/data/xmvn/configuration.xml

# CodeModel builds the iStack plugin which generates JAXB 4 sources.
# Reactor order provides both tools without an installed copy of JAXB.
cat > pom.xml <<'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.glassfish.jaxb</groupId>
  <artifactId>jaxb-build</artifactId>
  <version>%{javax_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>old/istack-commons</module>
    <module>current/istack-commons</module>
    <module>javax/jaxb-ri</module>
    <module>jakarta/jaxb-ri</module>
  </modules>
</project>
EOF
legacy=old/istack-commons
istack=current/istack-commons
ri=jakarta/jaxb-ri
for dir in javax jakarta; do
    mkdir -p $dir/jaxb-ri/common-resources/legal
    cp $dir/{LICENSE,NOTICE}.md $dir/jaxb-ri/common-resources/legal/
    cp -a $dir/jaxb-ri/tools/config $dir/jaxb-ri/common-resources/
    %pom_xpath_set pom:project.build.commonResourcesDirectory "\${maven.multiModuleProjectDirectory}/$dir/jaxb-ri/common-resources" $dir/jaxb-ri
    %pom_remove_plugin :maven-assembly-plugin $dir/jaxb-ri
    %pom_remove_plugin :maven-dependency-plugin $dir/jaxb-ri
    %pom_remove_plugin :maven-enforcer-plugin $dir/jaxb-ri
    %pom_remove_plugin :buildnumber-maven-plugin $dir/jaxb-ri
    %pom_remove_plugin :maven-source-plugin $dir/jaxb-ri
    %pom_xpath_remove pom:Implementation-Build-Id $dir/jaxb-ri/runtime/impl
done
%pom_xpath_remove pom:Git-Revision javax/jaxb-ri

for dir in $legacy $istack; do
    %pom_remove_plugin :maven-enforcer-plugin $dir
    %pom_remove_plugin :buildnumber-maven-plugin $dir
    %pom_remove_plugin :glassfish-copyright-maven-plugin $dir
    %pom_remove_plugin :maven-source-plugin $dir
    %pom_remove_plugin :spotbugs-maven-plugin $dir
    %pom_xpath_remove pom:Implementation-Build-Id $dir
done
%pom_xpath_set pom:legal.doc.source '${maven.multiModuleProjectDirectory}/old' $legacy
mkdir -p $istack/common-resources/legal
cp current/{LICENSE,NOTICE}.md $istack/common-resources/legal/
%pom_xpath_set pom:project.build.commonResourcesDirectory '${maven.multiModuleProjectDirectory}/current/istack-commons/common-resources' $istack
%pom_remove_plugin :maven-assembly-plugin $istack
%pom_remove_plugin :maven-dependency-plugin $istack
%pom_xpath_set pom:codemodel.version %{jakarta_version} $istack
%pom_xpath_set pom:activation.version 2 $istack

for dir in $ri/codemodel $ri/external $ri/xsom; do
    %pom_xpath_set '/pom:project/pom:parent/pom:version' 2.0.6 $dir
    %pom_remove_plugin :maven-enforcer-plugin $dir
    %pom_remove_plugin :buildnumber-maven-plugin $dir
    %pom_remove_plugin :maven-source-plugin $dir
    %pom_xpath_remove pom:Implementation-Build-Id $dir
done
for dir in $ri/codemodel $ri/external; do
    %pom_xpath_set pom:project.build.commonResourcesDirectory '${maven.multiModuleProjectDirectory}/jakarta/jaxb-ri/common-resources' $dir
    %pom_remove_plugin :maven-assembly-plugin $dir
    %pom_remove_plugin :maven-dependency-plugin $dir
done
%pom_xpath_remove pom:Implementation-Build-Id $ri/core
%pom_xpath_set pom:activation-api.version 2 $ri/boms/bom
%pom_xpath_set pom:xml.bind-api.version 4 $ri/boms/bom
%pom_xpath_set pom:stax-ex.version 2 $ri/boms/bom

# Maven Resolver 1.9 exposes the underlying file directly.
sed -i 's/zipFile = new ZipFile(artifact.getPath().toFile())/zipFile = new ZipFile(artifact.getFile())/' \
    $istack/maven-plugin/src/main/java/com/sun/istack/maven/MetainfServicesCompilerMojo.java

# Use the current parser API to check CodeModel's generated initializer.
%pom_change_dep com.google.code.javaparser:javaparser com.github.javaparser:javaparser-core:any:test $ri/codemodel/codemodel
sed -i -e 's/import japa.parser.JavaParser;/import com.github.javaparser.StaticJavaParser;/' \
    -e 's/import japa.parser.ast/import com.github.javaparser.ast/' \
    -e 's/JavaParser.parse(bis, encoding)/StaticJavaParser.parse(bis, java.nio.charset.Charset.forName(encoding))/' \
    $ri/codemodel/codemodel/src/test/java/com/sun/codemodel/tests/JDefinedClassInstanceInitTest.java
# Compare the parsed XML through XMLUnit's core API.
%pom_change_dep xmlunit:xmlunit org.xmlunit:xmlunit-core:any:test $ri/external/rngom
sed -i -e 's/import org.custommonkey.xmlunit.XMLAssert;/import org.xmlunit.builder.DiffBuilder;/' \
    -e 's/XMLAssert.assertXMLEqual(input, output);/assertFalse(DiffBuilder.compare(new javax.xml.transform.stream.StreamSource(input)).withTest(new javax.xml.transform.stream.StreamSource(output)).checkForSimilar().build().hasDifferences());/' \
    $ri/external/rngom/src/test/java/com/sun/tools/rngom/digested/DXMLPrinterTest.java

# The full Activation module supplies both the API and the registries.
# Keep just that module on the JAXB 2 test module path.
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-surefire-plugin"]/pom:configuration' '
  <classpathDependencyExcludes>
    <classpathDependencyExclude>jakarta.activation:jakarta.activation-api</classpathDependencyExclude>
  </classpathDependencyExcludes>' javax/jaxb-ri/runtime/impl

# The parent coordinates have changed group, but share file names.
for module in jaxb-bom-ext jaxb-parent jaxb-runtime-parent jaxb-txw-parent; do
    %mvn_file "org.glassfish.jaxb:$module" "jakarta-xml-bind/$module"
done
for module in istack-commons istack-commons-runtime istack-commons-maven-plugin; do
    %mvn_file "com.sun.istack:$module" "istack-commons/$module"
done
# Preserve the default javax coordinates. Select Jakarta only for
# coordinates with a different API in the same artifact.
for module in jaxb-bom jaxb-runtime txw2; do
    %mvn_compat_version "org.glassfish.jaxb:$module:*::%{jakarta_version}" 4 %{jakarta_version}
done
for module in istack-commons istack-commons-runtime; do
    %mvn_compat_version "com.sun.istack:$module:*::%{jakarta_istack_version}" 4 %{jakarta_istack_version}
done
%mvn_package :jaxb-build __noinstall
%mvn_package com.sun.istack:istack-commons-maven-plugin plugin
%mvn_package com.sun.istack:*:*::%{istack_version} istack
%mvn_package com.sun.istack:*:*::%{jakarta_istack_version} jakarta-istack
%mvn_package :codemodel codemodel
%mvn_package :jaxb-codemodel-parent codemodel
%mvn_package :rngom tools
%mvn_package :xsom tools
%mvn_package :relaxng-datatype tools
%mvn_package :jaxb-external-parent tools
%mvn_package :txwc2 tools
%mvn_package '*:*:*::%{jakarta_version}' jakarta

%files -f .mfiles
%doc javax/README.md
%license javax/LICENSE.md javax/NOTICE.md

%files -n jakarta-xml-bind -f .mfiles-jakarta
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files -n istack-commons -f .mfiles-istack
%doc old/README.md
%license old/LICENSE.md old/NOTICE.md

%files -n jakarta-istack-commons -f .mfiles-jakarta-istack
%doc current/README.md
%license current/LICENSE.md current/NOTICE.md

%files -n istack-commons-maven-plugin -f .mfiles-plugin
%license current/LICENSE.md current/NOTICE.md

%files codemodel -f .mfiles-codemodel
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files tools -f .mfiles-tools
%license jakarta/LICENSE.md jakarta/NOTICE.md

%changelog
%autochangelog
