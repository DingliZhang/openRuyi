# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           palantir-javapoet
Version:        0.23.0
Release:        %autorelease
Summary:        Java source code generation library
License:        Apache-2.0
URL:            https://github.com/palantir/javapoet
VCS:            git:https://github.com/palantir/javapoet.git
#!RemoteAsset:  sha256:19078b87932e589d41df47ed73571fa7a25859b29a74b08a3d92bd283c48850d
Source0:        https://codeload.github.com/palantir/javapoet/tar.gz/refs/tags/%{version}#/javapoet-%{version}.tar.gz
#!RemoteAsset:  sha256:916fd75e3d42623004a25659057ae955f966b87f41af152ac26d157f7cc59027
Source1:        https://maven.aliyun.com/repository/central/com/palantir/javapoet/javapoet/%{version}/javapoet-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
The Palantir fork of JavaPoet builds Java source files from models of
types, methods and fields. It supports annotation processors and ahead-of-
time code generation.

%prep
%autosetup -n javapoet-%{version}
mv javapoet/src .
cp -p %{SOURCE1} pom.xml
# The Gradle publication records a dependency on the aggregation project.
%pom_remove_dep com.palantir.javapoet:javapoet-root

%pom_add_plugin :maven-jar-plugin . '
    <configuration>
        <archive>
            <manifestEntries>
                <Automatic-Module-Name>com.palantir.javapoet</Automatic-Module-Name>
            </manifestEntries>
        </archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
