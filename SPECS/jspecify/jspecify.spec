# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jspecify
Version:        1.0.0
Release:        %autorelease
Summary:        Standard Java nullness annotations
License:        Apache-2.0
URL:            https://jspecify.dev/
VCS:            git:https://github.com/jspecify/jspecify.git
#!RemoteAsset:  sha256:ea6b464eb6c720362c4cc9887739108f392dde5bb7805111a892f00a921c3fa1
Source0:        https://codeload.github.com/jspecify/jspecify/tar.gz/refs/tags/v%{version}#/%{name}-%{version}.tar.gz
# Use the released Maven metadata for the source project's Gradle Java module.
#!RemoteAsset:  sha256:cdab929a3b95211f43d2090c5e2d0dfe8465960e378bc32b35841dab324433a6
Source1:        https://maven.aliyun.com/repository/central/org/jspecify/jspecify/%{version}/jspecify-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local

%description
JSpecify provides annotations for describing the nullness of Java types.

%prep
%autosetup
cp -p %{SOURCE1} pom.xml
# NullMarked includes the Java 9 MODULE target in its Java 8 class file.
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:3.12.1 . '
<configuration><source>8</source><target>8</target></configuration>
<executions>
  <execution>
    <id>compile-module-descriptor</id>
    <phase>compile</phase>
    <goals><goal>compile</goal></goals>
    <configuration>
      <release>9</release>
      <compileSourceRoots>
        <compileSourceRoot>${project.basedir}/src/java9/java</compileSourceRoot>
      </compileSourceRoots>
      <compilerArgs>
        <arg>--patch-module</arg>
        <arg>org.jspecify=${project.build.outputDirectory}</arg>
      </compilerArgs>
      <multiReleaseOutput>true</multiReleaseOutput>
    </configuration>
  </execution>
</executions>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin:3.3.0 . '
<configuration>
  <archive>
    <manifestEntries>
      <Multi-Release>true</Multi-Release>
      <Bundle-ManifestVersion>2</Bundle-ManifestVersion>
      <Bundle-SymbolicName>org.jspecify.jspecify</Bundle-SymbolicName>
      <Bundle-Name>JSpecify annotations</Bundle-Name>
      <Bundle-Version>%{version}</Bundle-Version>
      <Bundle-Vendor>The JSpecify Authors</Bundle-Vendor>
      <Bundle-DocURL>https://jspecify.dev/docs/start-here</Bundle-DocURL>
      <Bundle-License>https://www.apache.org/licenses/LICENSE-2.0</Bundle-License>
      <Export-Package>org.jspecify.annotations;version="%{version}"</Export-Package>
    </manifestEntries>
  </archive>
</configuration>'

%check
jar tf target/jspecify-%{version}.jar > annotation-contents
grep -Fx 'org/jspecify/annotations/NullMarked.class' annotation-contents
grep -Fx 'org/jspecify/annotations/Nullable.class' annotation-contents
grep -Fx 'META-INF/versions/9/module-info.class' annotation-contents

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
