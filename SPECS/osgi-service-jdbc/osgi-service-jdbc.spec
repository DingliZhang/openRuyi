# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.osgi.service.jdbc

Name:           osgi-service-jdbc
Version:        1.1.0
Release:        %autorelease
Summary:        OSGi JDBC service API
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:935bbe30bd3e39da6802118e2b526347e0610b64bcc8d758cc6e2d37cc621de9
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/8.1.0.cmpn#/osgi-8.1.0.cmpn.tar.gz
#!RemoteAsset:  sha256:b08d9623c0cce5ca366026da96575b305fcf526b5893b17520ef413c4da24c42
Source1:        https://maven.aliyun.com/repository/central/org/osgi/%{artifact}/%{version}/%{artifact}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
The OSGi JDBC service API defines the DataSourceFactory interface used
by database drivers to register and create JDBC data sources.

%prep
%autosetup -c -T
tar -xf %{SOURCE0} --strip-components=1 \
    osgi-8.1.0.cmpn/%{artifact}/src/org/osgi \
    osgi-8.1.0.cmpn/LICENSE osgi-8.1.0.cmpn/NOTICE
install -d src/main/java src/main/resources/META-INF
cp -a %{artifact}/src/org src/main/java/
install -pm 0644 LICENSE NOTICE src/main/resources/META-INF/
cp -p %{SOURCE1} pom.xml
%pom_xpath_inject pom:project '<packaging>bundle</packaging>'
%pom_add_plugin org.apache.felix:maven-bundle-plugin . '
  <extensions>true</extensions>
  <configuration>
    <instructions>
      <Bundle-SymbolicName>%{artifact}</Bundle-SymbolicName>
      <Export-Package>%{artifact}</Export-Package>
    </instructions>
  </configuration>'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
