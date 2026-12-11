# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javax-servlet-api
Version:        4.0.1
Release:        %autorelease
Summary:        Java Servlet 4 API
License:        CDDL-1.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://jakarta.ee/
#!RemoteAsset:  sha256:a2826761ae88535afb0a3a049eacc846494e22627a1dcf14de37b956ca8748d6
Source0:        https://maven.aliyun.com/repository/central/javax/servlet/javax.servlet-api/%{version}/javax.servlet-api-%{version}-sources.jar
Source1:        javax.servlet-api.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  unzip

%description
The Java Servlet 4 API defines the javax.servlet classes and interfaces
implemented by servlet containers.

%prep
%autosetup -c -T
unzip -q %{SOURCE0} -d source
install -d src/main/java src/main/resources/META-INF
cp -a source/javax src/main/java/
find src/main/java -type f ! -name '*.java' -delete
(
    cd source
    find javax -type f ! -name '*.java' -exec cp --parents -p '{}' ../src/main/resources/ \;
)
cp -p source/META-INF/LICENSE.txt src/main/resources/META-INF/
cp -p %{SOURCE1} pom.xml

%check
jar tf target/javax.servlet-api-%{version}.jar > jar-contents
grep -Fx javax/servlet/Servlet.class jar-contents
grep -Fx javax/servlet/http/HttpServlet.class jar-contents
grep -Fx javax/servlet/http/LocalStrings.properties jar-contents

%files -f .mfiles
%license source/META-INF/LICENSE.txt

%changelog
%autochangelog
