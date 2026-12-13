# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Jazzer's native test engine is not packaged in openRuyi.
%bcond jazzer 0

Name:           compress-lzf
Version:        1.2.1
Release:        %autorelease
Summary:        LZF and GZIP codecs for Java
License:        Apache-2.0
URL:            https://github.com/ning/compress
VCS:            git:https://github.com/ning/compress.git
#!RemoteAsset:  sha256:d6d89d848c73d412943580e92fb83c7c89165d7fcd34e9938e0b15e77f946387
Source0:        https://codeload.github.com/ning/compress/tar.gz/refs/tags/%{name}-%{version}#/compress-%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(com.fasterxml:oss-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  junit-bom
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
%if %{with jazzer}
BuildRequires:  mvn(com.code-intelligence:jazzer-junit)
%endif

%description
This library implements the LZF compression format, parallel LZF output
streams and GZIP input and output streams for Java.

%prep
%autosetup -n compress-%{name}-%{version}
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-javadoc-plugin
%if %{without jazzer}
%pom_remove_dep com.code-intelligence:jazzer-junit
%pom_xpath_inject 'pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration' \
    '<testExcludes><testExclude>**/TestFuzzUnsafeLZF.java</testExclude></testExcludes>'
%endif

# Compile the supplied descriptor directly with the modular JDK.
%pom_remove_plugin :moditect-maven-plugin
%pom_add_plugin :maven-compiler-plugin . '
  <executions>
    <execution>
      <id>module-info</id>
      <phase>prepare-package</phase>
      <goals><goal>compile</goal></goals>
      <configuration>
        <release>9</release>
        <compileSourceRoots>
          <compileSourceRoot>${project.basedir}/src/moditect</compileSourceRoot>
        </compileSourceRoots>
        <compilerArgs>
          <arg>--patch-module</arg>
          <arg>com.ning.compress.lzf=${project.build.outputDirectory}</arg>
        </compilerArgs>
      </configuration>
    </execution>
  </executions>'
%pom_xpath_inject "pom:plugin[pom:artifactId='maven-bundle-plugin']/pom:configuration/pom:instructions" \
    '<_includeresource>module-info.class=target/classes/module-info.class</_includeresource>'

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
