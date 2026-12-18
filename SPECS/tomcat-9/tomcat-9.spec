# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tomcat-9
Version:        9.0.125
Release:        %autorelease
Summary:        Apache Tomcat 9 JSP compiler and expression language implementation
License:        Apache-2.0 AND CDDL-1.0
URL:            https://tomcat.apache.org/
VCS:            git:https://github.com/apache/tomcat.git
#!RemoteAsset:  sha256:cb7a7053f16f501abcf006113503ca1ab3cfca975cf62776a17ebdfe293e3d1f
Source0:        https://archive.apache.org/dist/tomcat/tomcat-9/v%{version}/src/apache-tomcat-%{version}-src.tar.gz
Source1:        jasper.xml
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(javax.servlet.jsp:javax.servlet.jsp-api)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.eclipse.jdt:ecj)

%description
Jasper translates JavaServer Pages into servlets. This package provides
the JspC compiler, the JSP runtime, the Expression Language implementation
and the Tomcat libraries used to scan and parse web descriptors.

%prep
%autosetup -n apache-tomcat-%{version}-src
cp -p %{SOURCE1} .
mv java all-sources

# The Java EE 8 ExpressionFactory finder reads only the first line.
# Keep the license comments after the provider declaration.
provider=res/META-INF/jasper-el.jar/services/javax.el.ExpressionFactory
sed -n -i -e '/^#/H' -e '/^org[.]/ { G; p; }' "$provider"

# Java EE consumers must use Jasper and its support libraries from the same series.
%mvn_compat_version 'org.apache.tomcat:*' 9 %{version}

# Use the system Java EE APIs in place of Tomcat's copies.
cd res/maven
sed -i 's/@MAVEN.DEPLOY.VERSION@/%{version}/g' tomcat-*.pom
%pom_change_dep :tomcat-servlet-api javax.servlet:javax.servlet-api:any tomcat-api.pom tomcat-jasper.pom
%pom_change_dep :tomcat-jsp-api javax.servlet.jsp:javax.servlet.jsp-api:any tomcat-jasper.pom
%pom_change_dep :tomcat-el-api jakarta.el:jakarta.el-api:3 tomcat-jasper.pom tomcat-jasper-el.pom

%build
cp=$(xmvn-resolve -c biz.aQute.bnd:biz.aQute.bndlib jakarta.el:jakarta.el-api:3 \
    javax.servlet:javax.servlet-api javax.servlet.jsp:javax.servlet.jsp-api org.eclipse.jdt:ecj)
%ant -f jasper.xml -Dexecute.download=false -Djasper.classpath="$cp"

%mvn_artifact res/maven/tomcat-juli.pom output/build/bin/tomcat-juli.jar
for jar in tomcat-util tomcat-api tomcat-util-scan jasper-el jasper; do
    %mvn_artifact "res/maven/tomcat-${jar#tomcat-}.pom" "output/build/lib/$jar.jar"
done

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
