# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jcuda
Version:        12.6.0
Release:        %autorelease
Summary:        Java API for the CUDA runtime and driver APIs
License:        MIT
URL:            https://github.com/jcuda/jcuda
VCS:            git:https://github.com/jcuda/jcuda.git
#!RemoteAsset:  sha256:d27a84ac0c3672f454b5fd215b4df4829f46b534b337c83995ff896a32a41d8e
Source0:        https://codeload.github.com/jcuda/jcuda/tar.gz/refs/tags/version-%{version}-RC00#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.jcuda:jcuda-parent:pom:)

%description
JCuda provides Java declarations for the CUDA runtime and driver APIs.
Applications load the matching native libraries from java.library.path
on systems with the NVIDIA CUDA runtime.

%prep
%autosetup -n %{name}-version-%{version}-RC00
mv JCudaJava/{pom.xml,src} .
# LibUtils loads libraries from java.library.path first. Mark the fallback
# classifier as optional because the Java API is architecture independent.
%pom_xpath_inject "pom:dependency[pom:artifactId='%{name}-natives']" '<optional>true</optional>'

%build
mkdir -p target/{classes,test-classes}
find src/main/java -name '*.java' | LC_ALL=C sort > main.sources
find src/test/java -name '*.java' | LC_ALL=C sort > test.sources
classpath="$(xmvn-resolve junit:junit)"
javac --release 8 -d target/classes @main.sources
javac --release 8 -cp "target/classes:$classpath" -d target/test-classes @test.sources
jar --create --file target/%{name}.jar -C target/classes .
%mvn_artifact pom.xml target/%{name}.jar

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
