# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


%global jdt_tag R4_29

Name:           ecj
Version:        3.35.0
Release:        %autorelease
Summary:        Eclipse Java batch compiler
License:        EPL-2.0
URL:            https://eclipse.dev/jdt/
VCS:            git:https://github.com/eclipse-jdt/eclipse.jdt.core.git
#!RemoteAsset:  sha256:b3cf55f76113ea78cce3825a4c25c2ce16654a7282938724edfa8ce5c9237c62
Source0:        https://codeload.github.com/eclipse-jdt/eclipse.jdt.core/tar.gz/refs/tags/%{jdt_tag}#/eclipse.jdt.core-%{jdt_tag}.tar.gz
#!RemoteAsset:  sha256:f5991cbcc06efe377176cef546c4b85ba0de3f1fee0edb60759ec1ff9950a453
Source1:        https://maven.aliyun.com/repository/central/org/eclipse/jdt/%{name}/%{version}/%{name}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.source=17 -Dmaven.compiler.target=17 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
Requires:       javapackages-tools

%description
The standalone Eclipse compiler provides a command line compiler, an Ant
adapter and a JavaCompiler service. This release accepts Java 1.4 source,
including packages whose names became keywords in later Java releases.

%prep
%autosetup -c -T
# Only the batch compiler is built. Leave the IDE test workspaces and
# the prebuilt annotation processing API in the source archive.
batch=org.eclipse.jdt.core.compiler.batch
tar -xf %{SOURCE0} --strip-components=1 \
    eclipse.jdt.core-%{jdt_tag}/LICENSE \
    eclipse.jdt.core-%{jdt_tag}/NOTICE \
    eclipse.jdt.core-%{jdt_tag}/"$batch"/src \
    eclipse.jdt.core-%{jdt_tag}/"$batch"/META-INF \
    eclipse.jdt.core-%{jdt_tag}/"$batch"/about.html

# Use the published standalone compiler POM. The Tycho reactor builds the IDE.
cp -p %{SOURCE1} pom.xml
%pom_add_dep org.apache.ant:ant::provided
%pom_xpath_inject pom:project '
  <build>
    <sourceDirectory>org.eclipse.jdt.core.compiler.batch/src</sourceDirectory>
    <resources>
      <resource>
        <directory>org.eclipse.jdt.core.compiler.batch/src</directory>
        <excludes><exclude>**/*.java</exclude></excludes>
      </resource>
      <resource>
        <directory>org.eclipse.jdt.core.compiler.batch</directory>
        <includes><include>META-INF/services/**</include><include>META-INF/eclipse.inf</include><include>about.html</include></includes>
      </resource>
    </resources>
  </build>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>org.eclipse.jdt.core.compiler.batch/META-INF/MANIFEST.MF</manifestFile></archive></configuration>'
sed -i 's/^Bundle-Version: %{version}.qualifier$/Bundle-Version: %{version}/' "$batch/META-INF/MANIFEST.MF"
sed -i 's/bundle_qualifier/%{jdt_tag}/; s/bundle_version/%{version}/' \
    "$batch/src/org/eclipse/jdt/internal/compiler/batch/messages.properties"

%install -a
%jpackage_script org.eclipse.jdt.internal.compiler.batch.Main "" "" ecj/ecj ecj true

%files -f .mfiles
%doc org.eclipse.jdt.core.compiler.batch/about.html
%license LICENSE NOTICE
%{_bindir}/ecj

%changelog
%autochangelog
