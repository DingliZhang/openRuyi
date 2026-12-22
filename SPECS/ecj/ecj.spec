# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global jdt_tag R4_42
%global annotation_version 2.4.100

Name:           ecj
Version:        3.47.0
%global ecj_version %{version}
Release:        %autorelease
Summary:        Eclipse Java batch compiler
License:        EPL-2.0
URL:            https://eclipse.dev/jdt/
VCS:            git:https://github.com/eclipse-jdt/eclipse.jdt.core.git
#!RemoteAsset:  sha256:a9dcc6516c76e022f6c028d01f3f99c42b61e7b1b70871021f4e67ee8d7d772b
Source0:        https://codeload.github.com/eclipse-jdt/eclipse.jdt.core/tar.gz/refs/tags/%{jdt_tag}#/eclipse.jdt.core-%{jdt_tag}.tar.gz
#!RemoteAsset:  sha256:ca87919b4d909220a88990a3a42740876ab2fbbc696dceadbf68ad031cd1bcdc
Source1:        https://maven.aliyun.com/repository/central/org/eclipse/jdt/%{name}/%{version}/%{name}-%{version}.pom
#!RemoteAsset:  sha256:7ea61aca8f70e07d8f1a0c166ae462fc5a81f12c26c3b081fc25d7d2cbb434ea
Source2:        https://maven.aliyun.com/repository/central/org/eclipse/jdt/org.eclipse.jdt.annotation/%{annotation_version}/org.eclipse.jdt.annotation-%{annotation_version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.source=17
BuildOption(build):  -Dmaven.compiler.target=17
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
Requires:       javapackages-tools

%description
The standalone Eclipse compiler provides a command line compiler, an Ant
adapter and a JavaCompiler service. It supports modern Java source
levels for Eclipse JDT and server-side JSP compilation.

%package -n eclipse-jdt-annotation
Version:        %{annotation_version}
Summary:        Eclipse JDT annotations for null analysis

%description -n eclipse-jdt-annotation
Java type annotations for specifying null contracts in source code
and checking them with the Eclipse Java compiler.

%prep
%autosetup -c -T
# Extract the compiler and null annotations without the IDE test workspaces
# or prebuilt annotation processing API.
annotations=org.eclipse.jdt.annotation
batch=org.eclipse.jdt.core.compiler.batch
tar -xf %{SOURCE0} --strip-components=1 \
    eclipse.jdt.core-%{jdt_tag}/pom.xml \
    eclipse.jdt.core-%{jdt_tag}/"$annotations"/{src,META-INF,bundle.properties,about.html} \
    eclipse.jdt.core-%{jdt_tag}/LICENSE \
    eclipse.jdt.core-%{jdt_tag}/NOTICE \
    eclipse.jdt.core-%{jdt_tag}/"$batch"/src \
    eclipse.jdt.core-%{jdt_tag}/"$batch"/META-INF \
    eclipse.jdt.core-%{jdt_tag}/"$batch"/about.html

# Retain the upstream module list and use the published standalone POMs
# in place of the IDE's Tycho build.
%pom_xpath_remove '/pom:project/pom:parent|/pom:project/pom:build|/pom:project/pom:profiles'
%pom_xpath_inject pom:project '<version>4.42.0</version>'
%pom_xpath_remove '/pom:project/pom:modules/pom:module[. != "org.eclipse.jdt.annotation" and . != "org.eclipse.jdt.core.compiler.batch"]'
cp -p %{SOURCE1} "$batch/pom.xml"
cp -p %{SOURCE2} "$annotations/pom.xml"
%pom_add_dep org.apache.ant:ant::provided org.eclipse.jdt.core.compiler.batch

for module in "$batch" "$annotations"; do
    %pom_xpath_inject pom:project '
      <build>
        <sourceDirectory>src</sourceDirectory>
        <resources>
          <resource>
            <directory>src</directory>
            <excludes><exclude>**/*.java</exclude></excludes>
          </resource>
          <resource>
            <directory>.</directory>
            <includes>
              <include>META-INF/services/**</include>
              <include>META-INF/eclipse.inf</include>
              <include>about.html</include>
              <include>bundle.properties</include>
            </includes>
          </resource>
        </resources>
      </build>' "$module"
    %pom_add_plugin :maven-jar-plugin "$module" \
        '<configuration><archive><manifestFile>META-INF/MANIFEST.MF</manifestFile></archive></configuration>'
    sed -i '/^Bundle-Version:/s/\.qualifier$//' "$module/META-INF/MANIFEST.MF"
done
%pom_add_plugin :maven-compiler-plugin org.eclipse.jdt.annotation '<configuration><release>8</release></configuration>'
sed -i 's/bundle_qualifier/%{jdt_tag}/; s/bundle_version/%{ecj_version}/' \
    "$batch/src/org/eclipse/jdt/internal/compiler/batch/messages.properties"
%mvn_package :eclipse.jdt.core __noinstall
%mvn_package :org.eclipse.jdt.annotation annotation

%install -a
%jpackage_script org.eclipse.jdt.internal.compiler.batch.Main "" "" ecj/ecj ecj true

%files -n eclipse-jdt-annotation -f .mfiles-annotation
%doc org.eclipse.jdt.annotation/about.html
%license LICENSE NOTICE

%files -f .mfiles
%doc org.eclipse.jdt.core.compiler.batch/about.html
%license LICENSE NOTICE
%{_bindir}/ecj

%changelog
%autochangelog
