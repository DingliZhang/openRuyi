# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jcublas
Version:        12.6.0
Release:        %autorelease
Summary:        Java API for the cuBLAS linear algebra routines
License:        MIT
URL:            https://github.com/jcuda/jcublas
VCS:            git:https://github.com/jcuda/jcublas.git
#!RemoteAsset:  sha256:b9966e33923e97af950ca64d56a984bcbda5a100c2706a51203f4a9ccc9fd6a5
Source0:        https://codeload.github.com/jcuda/jcublas/tar.gz/refs/tags/version-%{version}-RC00#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.jcuda:jcuda)
BuildRequires:  mvn(org.jcuda:jcuda-parent:pom:)

%description
JCublas provides Java declarations for the cuBLAS linear algebra routines.
Applications load the matching native libraries from java.library.path
on systems with the NVIDIA CUDA runtime.

%prep
%autosetup -n %{name}-version-%{version}-RC00
mv JCublasJava/{pom.xml,src} .
# LibUtils loads libraries from java.library.path first. Mark the fallback
# classifier as optional because the Java API is architecture independent.
%pom_xpath_inject "pom:dependency[pom:artifactId='%{name}-natives']" '<optional>true</optional>'

%build
mkdir -p target/{classes,test-classes}
find src/main/java -name '*.java' | LC_ALL=C sort > main.sources
find src/test/java -name '*.java' | LC_ALL=C sort > test.sources
classpath="$(xmvn-resolve org.jcuda:jcuda)"
javac --release 8 -cp "$classpath" -d target/classes @main.sources
javac --release 8 -cp "target/classes:$classpath:$(xmvn-resolve junit:junit)" -d target/test-classes @test.sources
jar --create --file target/%{name}.jar -C target/classes .
%mvn_artifact pom.xml target/%{name}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
