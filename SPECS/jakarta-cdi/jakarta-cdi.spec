# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global javax_version 2.0.2

Name:           jakarta-cdi
Version:        4.1.0
Release:        %autorelease
Summary:        Jakarta Contexts and Dependency Injection APIs
License:        Apache-2.0
URL:            https://jakarta.ee/specifications/cdi/
VCS:            git:https://github.com/jakartaee/cdi.git
#!RemoteAsset:  sha256:f20edea3dcaa39c97b21fb268ab1d9b061807b036b4e64d91e7a39b5c757c78e
Source0:        https://codeload.github.com/jakartaee/cdi/tar.gz/refs/tags/%{version}#/cdi-%{version}.tar.gz
#!RemoteAsset:  sha256:0b912cfe45ec4e3ff00c98ea6eaa9bd7523c8c903788e64b8b991467b885620d
Source1:        https://codeload.github.com/jakartaee/cdi/tar.gz/refs/tags/%{javax_version}#/cdi-%{javax_version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -DskipSBOM

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.el:jakarta.el-api:3)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api:1)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:1.0.5)

%description
Jakarta CDI defines contexts, dependency injection and events for Java
applications. This package includes its language model and Expression
Language integration.

%global jakarta_version %{version}

%package -n javax-cdi
Version:        %{javax_version}
Summary:        Contexts and Dependency Injection API for javax.enterprise

%description -n javax-cdi
CDI 2 provides the javax.enterprise API used by Java EE applications.

%prep
%autosetup -n cdi-%{jakarta_version} -a 1
mv cdi-%{javax_version} javax
%pom_disable_module spec
%pom_disable_module ide-config
%pom_remove_plugin :formatter-maven-plugin
%pom_remove_plugin :impsort-maven-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-source-plugin

# CDI 2 retains the javax namespace in the Jakarta EE 8 coordinates.
%pom_xpath_inject pom:project/pom:modules '<module>javax/api</module>'
%pom_change_dep jakarta.inject:jakarta.inject-api javax.inject:javax.inject:any javax/api
%pom_change_dep jakarta.el:jakarta.el-api jakarta.el:jakarta.el-api:3 javax/api
%pom_change_dep jakarta.interceptor:jakarta.interceptor-api jakarta.interceptor:jakarta.interceptor-api:1 javax/api
%pom_remove_plugin :maven-javadoc-plugin javax/api
%mvn_compat_version jakarta.enterprise:jakarta.enterprise.cdi-api:*::%{javax_version} 2
%mvn_alias jakarta.enterprise:jakarta.enterprise.cdi-api:*::%{javax_version} javax.enterprise:cdi-api
%mvn_package jakarta.enterprise:jakarta.enterprise.cdi-api:*::%{javax_version} javax

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.md

%files -n javax-cdi -f .mfiles-javax
%doc javax/README.md
%license javax/LICENSE.txt

%changelog
%autochangelog
