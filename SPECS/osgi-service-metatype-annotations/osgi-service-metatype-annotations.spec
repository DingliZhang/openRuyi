# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.metatype.annotations

Name:           osgi-service-metatype-annotations
Version:        1.4.0
Release:        %autorelease
Summary:        OSGi Metatype annotations
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:df911c79f6c80473ede69ea639f35c8b9024569df823bae10a420959688b175e
Source0:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}-sources.jar
#!RemoteAsset:  sha256:f8ae51b0c24450a5cf1cbfd21343951ab4063df9cb373942437d23e94e130042
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source3:        https://www.apache.org/licenses/LICENSE-2.0.txt
#!RemoteAsset:  sha256:4cb1cd50f2b5f473218015dcbb0a7985c302d48ff57f149c584e3be27786d7af
Source4:        https://raw.githubusercontent.com/osgi/osgi/ac877b9fdaa36e26adb939cf9dd425e77243f449/osgi.companion/legal/jar/about.html
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.extender)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.implementation)
BuildRequires:  mvn(org.osgi:org.osgi.service.metatype)
BuildRequires:  unzip

%description
The org.osgi.service.metatype.annotations module provides the OSGi metatype annotations.

%prep
%autosetup -c -T
install -d src/main/java src/main/resources/OSGI-OPT/src
unzip -q %{SOURCE0} 'org/osgi/*' -d src/main/java
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
install -Dpm 0644 %{SOURCE3} src/main/resources/LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2018). All Rights Reserved./" %{SOURCE4} > src/main/resources/about.html
cp -p %{SOURCE1} pom.xml
# Older release POMs omit the APIs used to compile their source files.
%pom_add_dep org.osgi:osgi.annotation:8.1.0:provided
%pom_add_dep org.osgi:org.osgi.namespace.extender:1.0.1:provided
%pom_add_dep org.osgi:org.osgi.namespace.implementation:1.0.0:provided
%pom_add_dep org.osgi:org.osgi.service.metatype:1.4.0:provided
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%check
jar tf target/%{artifact}-%{version}.jar > target/jar-contents
grep -Fx about.html target/jar-contents
grep -Fx org/osgi/service/metatype/annotations/ObjectClassDefinition.class target/jar-contents
unzip -p target/%{artifact}-%{version}.jar META-INF/MANIFEST.MF | tr -d '\r' > target/bundle-manifest
grep -Fx 'Bundle-SymbolicName: %{artifact}' target/bundle-manifest
grep -F 'Export-Package: %{artifact};' target/bundle-manifest

%files -f .mfiles
%doc src/main/resources/about.html
%license src/main/resources/LICENSE

%changelog
%autochangelog
