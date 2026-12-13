# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           antlr
Version:        2.7.7
Release:        %autorelease
Summary:        ANTLR 2 parser generator and Java runtime
License:        ANTLR-PD
URL:            https://www.antlr2.org/
#!RemoteAsset:  sha256:853aeb021aef7586bda29e74a6b03006bcb565a755c86b66032d8ec31b67dbb9
Source0:        https://www.antlr2.org/download/antlr-%{version}.tar.gz
#!RemoteAsset:  sha256:100f793ba27f8b4e4204edb46171ebf36e54e0f94cfc02527fea07a0bb1fceb7
Source1:        https://maven.aliyun.com/repository/central/antlr/antlr/%{version}/antlr-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local

%description
ANTLR 2 generates lexers and parsers from grammar files. This package
includes the generator and the Java runtime used by the StringTemplate 3
grammars and applications that use the antlr namespace.

%prep
%autosetup
# The release contains all generated Java sources needed for a clean build.
find . -name '*.jar' -delete
%mvn_file antlr:antlr antlr

%build
mkdir classes
find antlr -name '*.java' | sort > sources
javac --release 8 -encoding ISO-8859-1 -d classes @sources
jar --create --file antlr.jar --main-class antlr.Tool -C classes .
%mvn_artifact %{SOURCE1} antlr.jar

%install -a
%jpackage_script antlr.Tool "" "" antlr antlr

%check
archive=$PWD/antlr.jar
pushd examples/java/calc
java -cp "$archive" antlr.Tool calc.g
javac --release 8 -cp "$archive" *.java
java -cp "$archive:." Calc < test.in | grep -Fx 'value is 23.0'
popd

%files -f .mfiles
%doc CHANGES.txt README.txt
%license LICENSE.txt
%{_bindir}/antlr

%changelog
%autochangelog
