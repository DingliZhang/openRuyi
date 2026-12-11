# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.util.function

Name:           osgi-util-function
Version:        1.2.0
Release:        %autorelease
Summary:        OSGi Functional interfaces
License:        Apache-2.0
URL:            https://www.osgi.org/
#!RemoteAsset:  sha256:cc1bbef6427a76289d5a73a4ca387c2bdebe03217f3a06f716a6559513c9418b
Source0:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}-sources.jar
#!RemoteAsset:  sha256:f4edd84181157d436818d46565d480379c1b07001d5cb130b406719729115ea8
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
Source2:        %{name}.mf
#!RemoteAsset:  sha256:b40930bbcf80744c86c46a12bc9da056641d722716c378f5659b9e555ef833e1
Source3:        https://raw.githubusercontent.com/osgi/osgi/r8-cmpn-final/LICENSE
#!RemoteAsset:  sha256:9095ce4629906ff31d2dc63d0b91194302463da2c3be0f8f714fdab77cd6b9ee
Source4:        https://raw.githubusercontent.com/osgi/osgi/r8-cmpn-final/NOTICE
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  unzip

%description
The org.osgi.util.function module provides the OSGi functional interfaces.

%prep
%autosetup -c -T
install -d src/main/java src/main/resources/OSGI-OPT/src
unzip -q %{SOURCE0} 'org/osgi/*' -d src/main/java
cp -a src/main/java/org src/main/resources/OSGI-OPT/src/
install -Dpm 0644 %{SOURCE3} src/main/resources/META-INF/LICENSE
install -Dpm 0644 %{SOURCE4} src/main/resources/META-INF/NOTICE
cp -p %{SOURCE1} pom.xml
# Keep the release's OSGi identity, imports and exports during bootstrapping.
cp -p %{SOURCE2} bundle.mf
%pom_add_plugin :maven-jar-plugin pom.xml '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%check
jar tf target/%{artifact}-%{version}.jar > target/jar-contents
grep -Fx org/osgi/util/function/Function.class target/jar-contents
unzip -p target/%{artifact}-%{version}.jar META-INF/MANIFEST.MF | tr -d '\r' > target/bundle-manifest
grep -Fx 'Bundle-SymbolicName: %{artifact}' target/bundle-manifest
grep -F 'Export-Package: %{artifact};' target/bundle-manifest

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE src/main/resources/META-INF/NOTICE

%changelog
%autochangelog
