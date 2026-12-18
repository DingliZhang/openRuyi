# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-is-terminal
Version:        0.1.1
Release:        %autorelease
Summary:        Terminal detection for Java applications
License:        Apache-2.0
URL:            https://github.com/alexarchambault/is-terminal
VCS:            git:https://github.com/alexarchambault/is-terminal.git
#!RemoteAsset:  sha256:cf509f36876a4aad1f005ba3e5fb7b500ddc1f80c456be3068e835f4247b0084
Source0:        https://codeload.github.com/alexarchambault/is-terminal/tar.gz/refs/tags/%{version}#/java-is-terminal-%{version}.tar.gz
#!RemoteAsset:  sha256:6b666c221711d8289cf2fb4f443fe728ec531348175da529056d7fcecbee6122
Source1:        https://maven.aliyun.com/repository/central/io/github/alexarchambault/is-terminal/%{version}/is-terminal-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt#/Apache-2.0.txt
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)

%description
IsTerminal checks whether a Java application has an interactive terminal.
On JDK 22 and later it uses the console terminal detection API.

%prep
%autosetup -n is-terminal-%{version}
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} LICENSE
mkdir -p src/main/java src/main/resources/META-INF/versions/22
cp -a is-terminal/src/. src/main/java/
# Match the multi-release layout of the upstream Mill build.
javac --release 22 -d src/main/resources/META-INF/versions/22 \
    jdk22/src/io/github/alexarchambault/isterminal/IsTerminal.java
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . '
    <configuration>
        <archive><manifestEntries><Multi-Release>true</Multi-Release></manifestEntries></archive>
    </configuration>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
