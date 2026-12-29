# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global bom_url https://maven.aliyun.com/repository/central/org/junit/junit-bom

Name:           junit-bom
Version:        6.1.3
Release:        %autorelease
Summary:        Maven dependency management for JUnit 5 and 6
License:        EPL-2.0
URL:            https://junit.org/
VCS:            git:https://github.com/junit-team/junit-framework.git
#!RemoteAsset:  sha256:a9000043610a3e90c852e779a6b1a8eb724a9f312cf5f7ddd57862b010c65dc8
Source0:        %{bom_url}/%{version}/junit-bom-%{version}.pom
#!RemoteAsset:  sha256:5aa4cd44c111add178d1c2e2fe36d58a484012c80167df925f826cd64d411bf0
Source1:        https://raw.githubusercontent.com/junit-team/junit-framework/r%{version}/LICENSE.md
# Keep the dependency management imported by JUnit, Surefire and Plugin Tools.
#!RemoteAsset:  sha256:4d0329cd9e72f2420e5ca15724cbfe6ffa6e5fd2888361516271190fdc342ed7
Source2:        %{bom_url}/5.9.3/junit-bom-5.9.3.pom
# Commons Parent 65 and Mojo Parent 80 import different patch releases.
#!RemoteAsset:  sha256:21c4b0286f4b20069577ff4b20978a85c100ac8a46b6f1c8672fbaab337bc3f2
Source3:        %{bom_url}/5.10.1/junit-bom-5.10.1.pom
#!RemoteAsset:  sha256:169dd904a4b0f6520cffe658cc62292bfe9f3c14a989fa92120724cde43a9968
Source4:        %{bom_url}/5.10.2/junit-bom-5.10.2.pom
# Flink, Maven Parent 45, HBase and Jackson Base, respectively.
#!RemoteAsset:  sha256:19d4b747b204805325b6334553296f986562277a4ac1cb5e593a5e4c4f5e4115
Source5:        %{bom_url}/5.11.4/junit-bom-5.11.4.pom
#!RemoteAsset:  sha256:fa68451ea830572ed43ffe51d75b6a05f7a5e665a602a51f49d6be02063a65f3
Source6:        %{bom_url}/5.13.1/junit-bom-5.13.1.pom
#!RemoteAsset:  sha256:d7a08a99b2502f0bb68cd4e1f984f0bf69324aaa208bd0f73366c03fc3548a42
Source7:        %{bom_url}/5.13.4/junit-bom-5.13.4.pom
#!RemoteAsset:  sha256:01b01dfa366550b40ac5760548a7d728b6109d17c451e83864d1e5e0ce862c94
Source8:        %{bom_url}/5.14.1/junit-bom-5.14.1.pom
# Maven Parent 47 and AssertJ use the last patch release in this set.
#!RemoteAsset:  sha256:ed2dcc7855bd460bccc93a1bf0c962e63b566ff7d8f1ded0f1f2593ba8183aaf
Source9:        %{bom_url}/5.14.2/junit-bom-5.14.2.pom
#!RemoteAsset:  sha256:5706e8f29a0a07f56efbbea4a0670793414194bb8d24d8143ba1e787a2f32856
Source10:       %{bom_url}/5.14.4/junit-bom-5.14.4.pom
# Jackson 3 still imports JUnit 6.0.0. The Mojo and Plexus parents use 5.14.5.
#!RemoteAsset:  sha256:b3d9832f5c11bbb6b0e62851b93aa29d278c39fb1a751eb771b46d004a216219
Source11:       %{bom_url}/6.0.0/junit-bom-6.0.0.pom
#!RemoteAsset:  sha256:9b23bf6b08a974ee294ffa6b47f9acc66c8676d1265e6c46039958894c2038c1
Source12:       %{bom_url}/5.14.5/junit-bom-5.14.5.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  maven-local

%description
JUnit bills of materials align the versions of the Jupiter, Platform and
Vintage modules. Each Maven import selects the original upstream POM.

%prep
%setup -q -c -T
cp -p %{SOURCE1} LICENSE.md
cp -p %{SOURCE0} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} %{SOURCE7} %{SOURCE8} %{SOURCE9} %{SOURCE10} %{SOURCE11} %{SOURCE12} .

%build
# Each POM manages its own versions. Never fall back to a different BOM.
for pom in junit-bom-*.pom; do
    v=${pom#junit-bom-}
    v=${v%.pom}
    %mvn_compat_version "org.junit:junit-bom:pom:$v" "$v"
    %mvn_artifact -Dtype=pom "$pom"
done

%files -f .mfiles
%license LICENSE.md

%changelog
%autochangelog
