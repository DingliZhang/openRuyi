# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           datanucleus-maven-plugin
Version:        6.0.0
Release:        %autorelease
Summary:        DataNucleus enhancer and schema tool Maven plugin
License:        Apache-2.0
URL:            https://www.datanucleus.org/
VCS:            git:https://github.com/datanucleus/datanucleus-maven-plugin.git
#!RemoteAsset:  sha256:f30d5b64333c945b20f0e56d4138fecc3faf871d10d0d661b6723bb4115eb7c3
Source0:        %{maven_central_mirror}/org/datanucleus/datanucleus-maven-plugin/6.0.0-release/datanucleus-maven-plugin-6.0.0-release-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)

%description
Maven plugin used by the Hive metastore to byte-code enhance JDO classes.
The Mojo invokes the enhancer through the project classpath, so the plugin
itself only needs the Maven and Plexus APIs at compile time.

%prep
%autosetup -c -T
cp -p %{SOURCE1} LICENSE
install -d src/main/java
(cd src/main/java && unzip -q %{SOURCE0} 'org/*')
rm -rf src/main/java/META-INF
cp -p %{SOURCE1} LICENSE-2.0.txt
cat > pom.xml <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.datanucleus</groupId>
  <artifactId>datanucleus-maven-plugin</artifactId>
  <version>6.0.0-release</version>
  <packaging>maven-plugin</packaging>
  <properties>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    <maven.compiler.release>8</maven.compiler.release>
  </properties>
  <dependencies>
    <dependency><groupId>org.apache.maven</groupId><artifactId>maven-plugin-api</artifactId><version>3.9.11</version></dependency>
    <dependency><groupId>org.apache.maven</groupId><artifactId>maven-artifact</artifactId><version>3.9.11</version></dependency>
    <dependency><groupId>org.codehaus.plexus</groupId><artifactId>plexus-utils</artifactId><version>3.5.1</version></dependency>
  </dependencies>
</project>
POM

%build
%mvn_build -j -f

%install
%mvn_install

%check
jar tf target/datanucleus-maven-plugin-6.0.0-release.jar | grep -Fx 'META-INF/maven/plugin.xml'
jar tf target/datanucleus-maven-plugin-6.0.0-release.jar | grep -Fx 'org/datanucleus/maven/EnhancerEnhanceMojo.class'
unzip -p target/datanucleus-maven-plugin-6.0.0-release.jar META-INF/maven/plugin.xml | grep -F '<goal>enhance</goal>'

%files -f .mfiles
%license LICENSE-2.0.txt

%changelog
%autochangelog
