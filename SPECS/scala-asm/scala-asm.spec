# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global upstream_version 9.9.0-scala-1

Name:           scala-asm
Version:        9.9.0.scala.1
Release:        %autorelease
Summary:        ASM bytecode library for the Scala compiler
License:        BSD-3-Clause
URL:            https://github.com/scala/scala-asm
#!RemoteAsset:  sha256:58b09df692a888634eb0c174e656adc3d4ecddc42f8cb6076b2b114fe9b12576
Source0:        https://github.com/scala/scala-asm/archive/refs/tags/v%{upstream_version}.tar.gz#/scala-asm-%{upstream_version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

%description
This fork of ASM provides bytecode generation and inspection classes in the
scala.tools.asm namespace for the Scala compiler.

%prep
%autosetup -n scala-asm-%{upstream_version}

%build
install -d target/classes/META-INF
find src/main/java -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -g -parameters -encoding UTF-8 -d target/classes @target/sources
install -pm 0644 LICENSE.txt target/classes/META-INF/
jar --create --file target/scala-asm.jar -C target/classes .

# Upstream publishes its Maven coordinates from build.sbt.
%mvn_compat_version org.scala-lang.modules:scala-asm %{upstream_version}
%mvn_artifact org.scala-lang.modules:scala-asm:%{upstream_version} target/scala-asm.jar

%install
%mvn_install

%check
jar tf target/scala-asm.jar > target/contents
grep -Fx scala/tools/asm/ClassReader.class target/contents
grep -Fx scala/tools/asm/tree/ClassNode.class target/contents

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
