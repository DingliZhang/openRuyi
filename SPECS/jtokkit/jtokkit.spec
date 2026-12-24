# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jtokkit
Version:        1.1.0
Release:        %autorelease
Summary:        Byte pair tokenizer and vocabulary data for OpenAI models
License:        MIT
URL:            https://github.com/knuddelsgmbh/jtokkit
VCS:            git:https://github.com/knuddelsgmbh/jtokkit.git
#!RemoteAsset:  sha256:fceec9cede4cbbac5999f23fcd8f16dbceab81487e0bec9a36a43f5f0add9de4
Source0:        https://codeload.github.com/knuddelsgmbh/jtokkit/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:71f8e830e333ab1f48e4d032ec54a2bb827a664f9caed1a5a3c87cd795bef1e0
Source1:        https://maven.aliyun.com/repository/central/com/knuddels/jtokkit/%{version}/jtokkit-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  maven-local

%description
JTokkit encodes and decodes token sequences for language models. Its
bundled vocabulary data lets Java applications count tokens offline.

%prep
%autosetup
# Build the Gradle library using its published Maven metadata.
rm gradle/wrapper/gradle-wrapper.jar
cp -p %{SOURCE1} pom.xml
mv lib/src .
%pom_xpath_inject pom:project '<properties>
    <maven.compiler.release>8</maven.compiler.release>
  </properties>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
