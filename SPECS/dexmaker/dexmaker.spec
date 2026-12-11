# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dexmaker
Version:        1.5
Release:        %autorelease
Summary:        Dalvik bytecode generator and proxy API for Java
License:        Apache-2.0
URL:            https://central.sonatype.com/artifact/org.droidparts.dexmaker/dexmaker
#!RemoteAsset:  sha256:efdbe5e53db4bb28479680e337202abd870c21a19258e0a509eb142cba2506bd
Source0:        https://maven.aliyun.com/repository/central/org/droidparts/dexmaker/dexmaker/%{version}/dexmaker-%{version}-sources.jar
#!RemoteAsset:  sha256:b7d90b82385f60c04b46446a655a19b16f00fec2516ab0c83833dc993f1b0f30
Source1:        https://maven.aliyun.com/repository/central/org/droidparts/dexmaker/dexmaker/%{version}/dexmaker-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  unzip

%description
Dexmaker generates DEX bytecode through a Java API and can load generated
classes and proxies when running on Android.

%prep
%autosetup -c -T
install -d src/main/java
unzip -q %{SOURCE0} '*.java' -d src/main/java
cp -p %{SOURCE1} pom.xml
install -Dpm 0644 %{SOURCE2} src/main/resources/META-INF/LICENSE

%check
jar tf target/%{name}-%{version}.jar > target/classes.list
grep -Fx org/droidparts/dexmaker/DexMaker.class target/classes.list
grep -Fx org/droidparts/dexmaker/stock/ProxyBuilder.class target/classes.list
grep -Fx org/droidparts/dexmaker/dx/dex/file/DexFile.class target/classes.list

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
