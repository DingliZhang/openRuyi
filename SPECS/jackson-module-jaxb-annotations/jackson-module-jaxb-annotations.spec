# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-module-jaxb-annotations
Version:        2.14.3
Release:        %autorelease
Summary:        Jackson JAXB annotations module
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-modules-base
#!RemoteAsset:  sha256:b60c59f06cb0d71ce9295b64719f98cbf356d905e19bb98fa0fc788558f445da
Source0:        https://maven.aliyun.com/repository/central/com/fasterxml/jackson/module/jackson-module-jaxb-annotations/%{version}/jackson-module-jaxb-annotations-%{version}-sources.jar
Source1:        jackson-module-jaxb-annotations.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3

%description
Jackson JAXB annotations module built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind):$(xmvn-resolve jakarta.xml.bind:jakarta.xml.bind-api)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/jackson-module-jaxb-annotations.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/jackson-module-jaxb-annotations.jar

%install
%mvn_install

%check
jar tf target/jackson-module-jaxb-annotations.jar | grep -Fx 'com/fasterxml/jackson/module/jaxb/JaxbAnnotationModule.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
