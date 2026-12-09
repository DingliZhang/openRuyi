# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           j2objc-annotations
Version:        3.0.0
Release:        %autorelease
Summary:        Annotations for the J2ObjC Java-to-Objective-C translator
License:        Apache-2.0
URL:            https://github.com/google/j2objc
VCS:            git:https://github.com/google/j2objc.git
# Use the Aliyun Maven Central mirror for downloads by the build service.
#!RemoteAsset:  sha256:bd60019a0423c3a025ef6ab24fe0761f5f45ffb48a8cca74a01b678de1105d38
Source0:        %{maven_central_mirror}/com/google/j2objc/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:23b3d039e168ad89dd114698e6dd7be383f4a2c577b8877d82c73a6515e74a17
Source1:        %{maven_central_mirror}/com/google/j2objc/%{name}/%{version}/%{name}-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip

%description
These Java annotations control source translation and interoperability
with Objective-C when building with J2ObjC.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE2} LICENSE-2.0.txt

%build
install -d target/classes/META-INF target/java9
find com -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
javac --release 9 --patch-module com.google.j2objc.annotations=target/classes \
    -d target/java9 module-info.java
install -pm 0644 LICENSE-2.0.txt target/classes/META-INF/
jar --create --file target/%{name}.jar -C target/classes . --release 9 -C target/java9 .
%mvn_artifact %{SOURCE1} target/%{name}.jar

%install
%mvn_install

%check
jar --describe-module --file target/%{name}.jar --release 9 > module-info
grep -F 'exports com.google.j2objc.annotations' module-info

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
