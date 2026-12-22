# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           picocli
Version:        4.7.7
Release:        %autorelease
Summary:        Java command line parser and help generator
License:        Apache-2.0
URL:            https://picocli.info/
VCS:            git:https://github.com/remkop/picocli.git
#!RemoteAsset:  sha256:8e02dd2d4582103e7020e10e3cb1188d9e7f9b281806c0a76a7ef6d1fdf64c25
Source0:        https://codeload.github.com/remkop/picocli/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
#!RemoteAsset:  sha256:1b18d363134df66631d2b9f7475068d734225ba389cdf9082a1bd8bda90d57d3
Source1:        https://maven.aliyun.com/repository/central/info/picocli/picocli/%{version}/picocli-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)

%description
Picocli supports annotated and programmatic command line interfaces,
nested subcommands, ANSI help and shell completion.

%prep
%autosetup
# The root POM in the Gradle tree is for an old preview release.
cp -p %{SOURCE1} pom.xml
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
    <extensions>true</extensions>
    <configuration>
      <instructions>
        <_include>bnd.bnd</_include>
        <Bundle-SymbolicName>picocli</Bundle-SymbolicName>
        <Specification-Title>picocli</Specification-Title>
        <Specification-Vendor>Remko Popma</Specification-Vendor>
        <Specification-Version>%{version}</Specification-Version>
        <Implementation-Title>picocli</Implementation-Title>
        <Implementation-Vendor>Remko Popma</Implementation-Vendor>
        <Implementation-Version>%{version}</Implementation-Version>
        <Main-Class>picocli.AutoComplete</Main-Class>
      </instructions>
    </configuration>'

%build -a
javac --release 9 --module-version %{version} \
    --patch-module info.picocli=target/classes \
    -d target/module-info/META-INF/versions/9 src/main/java9/module-info.java
echo 'Multi-Release: true' > target/module-info.mf
jar --update --file target/%{name}-%{version}.jar --manifest target/module-info.mf \
    -C target/module-info META-INF/versions/9/module-info.class

%files -f .mfiles
%doc README.md RELEASE-NOTES.md
%license LICENSE

%changelog
%autochangelog
