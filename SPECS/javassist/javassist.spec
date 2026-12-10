# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           javassist
Version:        3.30.2
Release:        %autorelease
Summary:        Java bytecode engineering toolkit
License:        Apache-2.0 OR LGPL-2.1-or-later OR MPL-1.1
URL:            https://www.javassist.org/
VCS:            git:https://github.com/jboss-javassist/javassist.git
#!RemoteAsset:  sha256:de11bb82b448696c55eec2bc595e7a804f010f1cf7bacb99e5403adc3b79c46c
Source0:        %{maven_central_mirror}/org/javassist/javassist/3.30.2-GA/javassist-3.30.2-GA-sources.jar
Source1:        LICENSE-apache
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Javassist is a Java bytecode engineering toolkit. This package builds the
upstream source artifact. The Maven artifact retains the upstream -GA version
suffix.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE-apache
cat > javassist.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.javassist</groupId><artifactId>javassist</artifactId><version>3.30.2-GA</version><packaging>jar</packaging></project>
POM
%build
install -d target/classes
find javassist -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > sources
javac --release 11 -encoding UTF-8 -d target/classes @sources
jar --create --file target/javassist.jar -C target/classes .
%mvn_artifact javassist.pom target/javassist.jar
%install
%mvn_install
%check
jar tf target/javassist.jar | grep -Fx 'javassist/util/proxy/ProxyFactory.class'
%files -f .mfiles
%license LICENSE-apache
%changelog
%autochangelog
