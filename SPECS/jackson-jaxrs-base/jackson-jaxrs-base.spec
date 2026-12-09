# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jackson-jaxrs-base
Version:        2.14.3
Release:        %autorelease
Summary:        Jackson JAX-RS base support
License:        Apache-2.0
URL:            https://github.com/FasterXML/jackson-jaxrs-providers
#!RemoteAsset:  sha256:88cee3e4dc6733aae997a789efc516d83e98aaa8bc7e2519b520b824c696a6d1
Source0:        https://maven.aliyun.com/repository/central/com/fasterxml/jackson/jaxrs/jackson-jaxrs-base/%{version}/jackson-jaxrs-base-%{version}-sources.jar
Source1:        jackson-jaxrs-base.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6

%description
Jackson JAX-RS base support built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve com.fasterxml.jackson.core:jackson-annotations):$(xmvn-resolve com.fasterxml.jackson.core:jackson-core):$(xmvn-resolve com.fasterxml.jackson.core:jackson-databind):$(xmvn-resolve jakarta.ws.rs:jakarta.ws.rs-api)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' ! -path './META-INF/versions/*' -exec cp --parents {} target/classes \;
jar --create --file target/jackson-jaxrs-base.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/jackson-jaxrs-base.jar

%install
%mvn_install

%check
jar tf target/jackson-jaxrs-base.jar | grep -Fx 'com/fasterxml/jackson/jaxrs/base/ProviderBase.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
