# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global istack_version 4.1.3

Name:           jakarta-xml-bind
Version:        4.0.10
Release:        %autorelease
Summary:        Jakarta XML Binding reference implementation
License:        BSD-3-Clause
URL:            https://github.com/eclipse-ee4j/jaxb-ri
VCS:            git:https://github.com/eclipse-ee4j/jaxb-ri.git
#!RemoteAsset:  sha256:536908c5d0201d3aed3c92b843d18b8afc805e01df8e9212f6ab7ee2e7a823ab
Source0:        https://codeload.github.com/eclipse-ee4j/jaxb-ri/tar.gz/refs/tags/%{version}-RI#/jaxb-ri-%{version}-RI.tar.gz
#!RemoteAsset:  sha256:bd7ac4448aa8b83408f7b14dbaa84c1e87c8fcc42fa2c76ba7edbb5facf083a2
Source1:        https://codeload.github.com/eclipse-ee4j/jaxb-istack-commons/tar.gz/refs/tags/%{istack_version}#/jaxb-istack-commons-%{istack_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8
BuildOption(build):  -pl
BuildOption(build):  jakarta/jaxb-ri/runtime/impl,jakarta/jaxb-ri/xjc
BuildOption(build):  -am

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.relaxng:relaxngDatatype)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(com.sun.xml.fastinfoset:FastInfoset)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(net.java.dev.msv:xsdlib)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.eclipse.angus:angus-activation)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:2.0.6)
BuildRequires:  mvn(org.jvnet.staxex:stax-ex:2)

%description
The Jakarta XML Binding runtime and core support for XML serialization
and the typed XML writer for the jakarta.xml.bind namespace.

%global jaxb_version %{version}

%package -n jakarta-istack-commons
Version:        %{istack_version}
Summary:        Common runtime utilities for Jakarta XML Binding

%description -n jakarta-istack-commons
Shared annotations, localization, logging and XML utilities for JAXB 4.

%package -n istack-commons-maven-plugin
Version:        %{istack_version}
Summary:        Maven plugin for generating JAXB annotations and resources

%description -n istack-commons-maven-plugin
The iStack plugin generates annotation wrappers, resource accessors
and service descriptors from project inputs.

%package -n jaxb-codemodel
Summary:        Java code generation library for XML Binding

%description -n jaxb-codemodel
CodeModel is a Java source code model and generator used by iStack and
the JAXB reference implementation.

%package -n jaxb-tools
Summary:        XML Schema compiler and parsers for JAXB

%description -n jaxb-tools
XJC compiles XML schemas into Java classes. This package also includes
the Relax NG and XML Schema parsers and the typed XML writer compiler.

%prep
%autosetup -c -a 1
mv jaxb-ri-%{jaxb_version}-RI jakarta
mv jaxb-istack-commons-%{istack_version} current

# CodeModel builds the iStack plugin which generates JAXB 4 sources.
# Reactor order provides both tools without an installed copy of JAXB.
cat > pom.xml <<'EOF'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.glassfish.jaxb</groupId>
  <artifactId>jaxb-build</artifactId>
  <version>%{jaxb_version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>current/istack-commons</module>
    <module>jakarta/jaxb-ri</module>
  </modules>
</project>
EOF
istack=current/istack-commons
ri=jakarta/jaxb-ri
mkdir -p jakarta/jaxb-ri/common-resources/legal
cp jakarta/{LICENSE,NOTICE}.md jakarta/jaxb-ri/common-resources/legal/
cp -a jakarta/jaxb-ri/tools/config jakarta/jaxb-ri/common-resources/
%pom_xpath_set pom:project.build.commonResourcesDirectory '${maven.multiModuleProjectDirectory}/jakarta/jaxb-ri/common-resources' jakarta/jaxb-ri
%pom_xpath_remove "pom:plugin/pom:dependencies/pom:dependency[pom:artifactId='ant-junit']" jakarta/jaxb-ri
%pom_remove_plugin :maven-assembly-plugin jakarta/jaxb-ri
%pom_remove_plugin :maven-dependency-plugin jakarta/jaxb-ri
%pom_remove_plugin :maven-enforcer-plugin jakarta/jaxb-ri
%pom_remove_plugin :buildnumber-maven-plugin jakarta/jaxb-ri
%pom_remove_plugin :maven-source-plugin jakarta/jaxb-ri
%pom_xpath_remove pom:Implementation-Build-Id jakarta/jaxb-ri/runtime/impl

# The iStack plugin declares JUnit at compile scope but uses it only in tests.
%pom_remove_dep junit:junit $istack/maven-plugin
%pom_remove_plugin :maven-enforcer-plugin $istack
%pom_remove_plugin :buildnumber-maven-plugin $istack
%pom_remove_plugin :glassfish-copyright-maven-plugin $istack
%pom_remove_plugin :maven-source-plugin $istack
%pom_remove_plugin :spotbugs-maven-plugin $istack
%pom_xpath_remove pom:Implementation-Build-Id $istack
mkdir -p $istack/common-resources/legal
cp current/{LICENSE,NOTICE}.md $istack/common-resources/legal/
%pom_xpath_set pom:project.build.commonResourcesDirectory '${maven.multiModuleProjectDirectory}/current/istack-commons/common-resources' $istack
%pom_remove_plugin :maven-assembly-plugin $istack
%pom_remove_plugin :maven-dependency-plugin $istack
%pom_xpath_set pom:codemodel.version %{jaxb_version} $istack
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

# XJC's Ant tests copy a private set of libraries into the build tree.
%pom_remove_plugin :maven-dependency-plugin $ri/xjc

for module in istack-commons istack-commons-runtime istack-commons-maven-plugin; do
    %mvn_file "com.sun.istack:$module" "istack-commons/$module"
done
# Preserve the default javax coordinates. Select Jakarta only for
# coordinates with a different API in the same artifact.
for module in jaxb-bom jaxb-runtime txw2; do
    %mvn_compat_version "org.glassfish.jaxb:$module" 4 %{jaxb_version}
done
for module in istack-commons istack-commons-runtime; do
    %mvn_compat_version "com.sun.istack:$module" 4 %{istack_version}
done
%mvn_package :jaxb-build __noinstall
%mvn_package com.sun.istack:istack-commons-maven-plugin plugin
%mvn_package com.sun.istack:* jakarta-istack
%mvn_package :codemodel-annotation-compiler codemodel
%mvn_package :codemodel codemodel
%mvn_package :jaxb-codemodel-parent codemodel
%mvn_package :jaxb-xjc tools
%mvn_package :rngom tools
%mvn_package :xsom tools
%mvn_package :relaxng-datatype tools
%mvn_package :jaxb-external-parent tools
%mvn_package :txwc2 tools

%files -f .mfiles
%doc jakarta/README.md
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files -n jakarta-istack-commons -f .mfiles-jakarta-istack
%doc current/README.md
%license current/LICENSE.md current/NOTICE.md

%files -n istack-commons-maven-plugin -f .mfiles-plugin
%license current/LICENSE.md current/NOTICE.md

%files -n jaxb-codemodel -f .mfiles-codemodel
%license jakarta/LICENSE.md jakarta/NOTICE.md

%files -n jaxb-tools -f .mfiles-tools
%license jakarta/LICENSE.md jakarta/NOTICE.md

%changelog
%autochangelog
