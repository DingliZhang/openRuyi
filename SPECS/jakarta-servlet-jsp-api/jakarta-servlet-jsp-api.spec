# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jakarta-servlet-jsp-api
Version:        3.1.1
Release:        %autorelease
Summary:        Jakarta Server Pages API for Servlet 6 applications
License:        Apache-2.0 AND (EPL-2.0 OR (GPL-2.0-only WITH Classpath-exception-2.0))
URL:            https://github.com/jakartaee/pages
VCS:            git:https://github.com/jakartaee/pages.git
#!RemoteAsset:  sha256:13004f0ce4dfd35f39021f53fe115570515967d1af085c1d06b8472590436061
Source0:        https://codeload.github.com/jakartaee/pages/tar.gz/refs/tags/%{version}-RELEASE#/pages-%{version}-RELEASE.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -f
BuildOption(build):  api/pom.xml

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(org.apache.tomcat:tomcat-servlet-api)

%description
Jakarta Server Pages 3.1 defines the jakarta.servlet.jsp interfaces
for templates and custom tags, including the legacy JSP expression
interfaces used by existing Jakarta Servlet applications.

%prep
%autosetup -n pages-%{version}-RELEASE
%pom_xpath_remove '/pom:project/pom:build|/pom:project/pom:parent' api
%pom_change_dep jakarta.servlet:jakarta.servlet-api org.apache.tomcat:tomcat-servlet-api:any api
# EL 6 removed ELResolver.getFeatureDescriptors. Keep the JSP 3.1
# methods available for callers compiled against the earlier API.
sed -i '/@Deprecated(forRemoval = true, since = "JSP 3.1")/{
    n
    /@Override/d
}' api/src/main/java/jakarta/servlet/jsp/el/{ImplicitObject,ScopedAttribute}ELResolver.java
%mvn_compat_version jakarta.servlet.jsp:jakarta.servlet.jsp-api 3 %{version}

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
