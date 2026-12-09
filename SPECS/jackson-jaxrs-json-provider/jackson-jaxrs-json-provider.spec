# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-jaxrs-json-provider
Version:        2.14.3
Release:        %autorelease
Summary:        Jackson JSON JAX-RS provider
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-jaxrs-providers
#!RemoteAsset:  sha256:d4831b07e5027b77cc820a7c044ce14bb50662cd02aa95c8ed557daa1732c04c
Source0:        https://maven.aliyun.com/repository/central/com/fasterxml/jackson/jaxrs/jackson-jaxrs-json-provider/%{version}/jackson-jaxrs-json-provider-%{version}-sources.jar
Source1:        jackson-jaxrs-json-provider.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson.jaxrs:jackson-jaxrs-base)
BuildRequires:  mvn(com.fasterxml.jackson.module:jackson-module-jaxb-annotations)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6

%description
Jackson JSON JAX-RS provider built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind):$(xmvn-resolve com.fasterxml.jackson.jaxrs:jackson-jaxrs-base):$(xmvn-resolve com.fasterxml.jackson.module:jackson-module-jaxb-annotations):$(xmvn-resolve jakarta.ws.rs:jakarta.ws.rs-api)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/jackson-jaxrs-json-provider.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/jackson-jaxrs-json-provider.jar

%install
%mvn_install

%check
jar tf target/jackson-jaxrs-json-provider.jar | grep -Fx 'com/fasterxml/jackson/jaxrs/json/JacksonJaxbJsonProvider.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
