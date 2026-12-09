# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-math
Version:        3.6.1
Release:        %autorelease
Summary:        Apache Commons mathematics and statistics library
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-math/
#!RemoteAsset:  sha256:46171449bcfb7d76912275ed1af9ef7de03f7eb1cb9a801e3faf304cc8f586a6
Source0:        https://archive.apache.org/dist/commons/math/source/commons-math3-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

%description
Apache Commons Math provides numerical algorithms and data structures for
statistics, probability, linear algebra, optimization, and related tasks.

%prep
%autosetup -n commons-math3-%{version}-src
# The downstream build uses javac, so the installed POM needs only the artifact metadata.
%pom_remove_parent

%build
install -d target/classes/META-INF
find src/main/java -name '*.java' -print | LC_ALL=C sort > target/sources.list
javac --release 8 -encoding UTF-8 -d target/classes @target/sources.list
cp -a src/main/resources/. target/classes/
install -pm 0644 LICENSE.txt NOTICE.txt target/classes/META-INF/
jar --create --file target/commons-math3.jar -C target/classes .
%mvn_artifact pom.xml target/commons-math3.jar

%install
%mvn_install

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
