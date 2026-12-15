# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# XMvn installs the Maven metadata and also uses this library.
%bcond bootstrap 1
%global fedora_source https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

Name:           qdox
Version:        2.1.0
Release:        %autorelease
Summary:        Java source parser for build tools
License:        Apache-2.0
URL:            https://github.com/paul-hammant/qdox
#!RemoteAsset:  sha256:e71b10a7ea98046dbc59e4e15ff2c65120c27610dfcdc91661054736adaebc2c
Source0:        %{fedora_source}/qdox.tar.zst/sha512/df4dabd19cae02c8c222575e5521d131da01163067b42e6989503f6330f65ef9a8a3aaaa7e798d8fb215b09243ee2b9fae66eb1a40f78a3665dfa3014527da12/qdox.tar.zst
BuildArch:      noarch
# JPB downstream adaptation for the available JFlex grammar generator.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/qdox/0001-Port-to-JFlex-1.7.0.patch
Patch0:         2000-port-to-jflex-1.7.patch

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
%autosetup -n downstream/qdox -p1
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
find src/main/java generated -name '*.java' > sources
javac --release 8 -d classes @sources
jar --create --file qdox.jar -C classes .
%{?jpb_env} %mvn_artifact pom.xml qdox.jar

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
