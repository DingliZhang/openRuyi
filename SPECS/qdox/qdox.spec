# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1

Name:           qdox
Version:        2.2.0
Release:        %autorelease
Summary:        Java source parser for build tools
License:        Apache-2.0
URL:            https://github.com/paul-hammant/qdox
#!RemoteAsset:  sha256:cccdd7bce4c71628384af06ced8a65d7864df1f318871d7974b6a770e7d020f8
Source0:        https://codeload.github.com/paul-hammant/qdox/tar.gz/refs/tags/qdox-%{version}#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  javapackages-tools
BuildRequires:  byaccj
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  jflex
BuildRequires:  xmvn
%endif

%description
Java source parser for build tools.

%prep
%autosetup -n qdox-qdox-%{version}
%pom_remove_parent

%build
grammar_dir="$PWD/src/grammar"
mkdir -p generated classes
%{?jpb_env} jflex -d generated src/grammar/commentlexer.flex src/grammar/lexer.flex
(
    cd generated
    byaccj -Jnorun -Jnoconstruct -Jclass=DefaultJavaCommentParser \
        -Jpackage=com.thoughtworks.qdox.parser.impl "$grammar_dir/commentparser.y"
    byaccj -Jnorun -Jnoconstruct -Jclass=Parser -Jimplements=CommentHandler \
        -Jsemantic=Value -Jpackage=com.thoughtworks.qdox.parser.impl -Jstack=500 \
        "$grammar_dir/parser.y"
)
find src/main/java generated -name '*.java' ! -name module-info.java > sources
javac --release 8 -d classes @sources
javac --release 11 --patch-module com.thoughtworks.qdox=classes -d classes src/main/java/module-info.java
jar --create --file qdox.jar -C classes .
%{?jpb_env} %mvn_artifact pom.xml qdox.jar

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
