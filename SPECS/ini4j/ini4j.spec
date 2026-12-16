# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ini4j
Version:        0.5.4
Release:        %autorelease
Summary:        Java reader and writer for INI files
License:        Apache-2.0
URL:            https://github.com/ini4j/ini4j
VCS:            git:https://github.com/ini4j/ini4j.git
#!RemoteAsset:  sha256:6222d4e8b1ab1bbc6e2250e18b1c8a116b60ece184f130021388cbf07a91844f
Source0:        https://codeload.github.com/ini4j/ini4j/tar.gz/refs/tags/ini4j-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  java-devel
BuildRequires:  maven-local

%description
Ini4j reads and writes configuration files with named sections and key
value pairs and supports property expansion and Windows INI syntax.

%prep
%autosetup -n ini4j-ini4j-%{version}
# Use upstream's Java 8 name to avoid the default Map.remove(Object, Object).
# https://github.com/ini4j/ini4j/blob/074f32e3fed07a0b08515aa9b841ce5f4cb4d00c/src/main/java/org/ini4j/Profile.java
sed -i 's/String remove(Object sectionName, Object optionName)/String removeOption(Object sectionName, Object optionName)/' \
    src/main/java/org/ini4j/{BasicProfile,Profile}.java

# Retrotranslator is used only by the JDK 1.4 backport. Compile the
# regular sources and keep the optional dependency in the published POM.

%build
mkdir classes
find src/main/java -name '*.java' | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -d classes @sources
jar --create --file %{name}.jar -C classes .
%mvn_artifact pom.xml %{name}.jar

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
