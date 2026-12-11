# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javax-servlet-api-3.1
Version:        3.1.0
Release:        %autorelease
Summary:        Versioned Javax Servlet 3.1 API
License:        CDDL-1.0 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/javaee/servlet-spec
#!RemoteAsset:  sha256:5c6d640f01e8e7ffdba21b2b75c0f64f0c30fd1fc3372123750c034cb363012a
Source0:        https://maven.aliyun.com/repository/central/javax/servlet/javax.servlet-api/%{version}/javax.servlet-api-%{version}-sources.jar
#!RemoteAsset:  sha256:b31109e22ea3f2df1ad7955432e718a35def50ae6c19698034afa8a0cf9e9069
Source1:        https://maven.aliyun.com/repository/central/javax/servlet/javax.servlet-api/%{version}/javax.servlet-api-%{version}.pom
Source2:        javax.servlet-api.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  unzip

%description
The released Javax Servlet 3.1 interfaces and resources for applications
that compile against the Servlet 3.1 contract.

%prep
%autosetup -c -T
install -d src/main/java src/main/resources/META-INF
unzip -q %{SOURCE0} 'javax/servlet/*.java' -d src/main/java
unzip -q %{SOURCE0} 'javax/servlet/*.properties' 'META-INF/LICENSE.txt' -d src/main/resources
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} servlet-api.mf
%pom_remove_parent
%pom_xpath_remove pom:project/pom:build
%pom_add_plugin :maven-jar-plugin . '<configuration><archive><manifestFile>servlet-api.mf</manifestFile></archive></configuration>'

%mvn_compat_version javax.servlet:javax.servlet-api %{version}

%check
jar tf target/javax.servlet-api-%{version}.jar > target/jar-contents
grep -Fx 'javax/servlet/ServletContext.class' target/jar-contents
grep -Fx 'javax/servlet/http/LocalStrings.properties' target/jar-contents

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE.txt

%changelog
%autochangelog
