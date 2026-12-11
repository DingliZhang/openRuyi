# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           javax-activation
Version:        1.2.0
Release:        %autorelease
Summary:        JavaBeans Activation Framework for the javax namespace
License:        CDDL-1.1 OR (GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://github.com/javaee/activation
VCS:            git:https://github.com/javaee/activation.git
#!RemoteAsset:  sha256:009d02f3d5bf948a5bf738a9a1f831aa90ce6a9db039ef57713ef54ad0e77c87
Source0:        https://codeload.github.com/javaee/activation/tar.gz/refs/tags/JAF-1_2_0#/%{name}-%{version}.tar.gz
Source1:        javax.activation.mf
Source2:        javax.activation-api.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
JavaBeans Activation Framework discovers MIME types and supplies data
handlers for JavaMail and other javax applications.

%package api
Summary:        JavaBeans Activation Framework API

%description api
The separately published javax.activation API classes.

%prep
%autosetup -n activation-JAF-1_2_0
%pom_remove_parent
%pom_disable_module demo
%pom_xpath_remove pom:project/pom:profiles
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :maven-bundle-plugin
%pom_remove_plugin -r :osgiversion-maven-plugin
%pom_remove_plugin -r :build-helper-maven-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :maven-javadoc-plugin
%pom_remove_plugin -r :maven-compiler-plugin
%pom_remove_plugin -r :findbugs-maven-plugin
%pom_remove_plugin :maven-dependency-plugin activationapi

# Compile the same API sources used by the full implementation reactor.
install -d activationapi/src/main/java
cp -a activation/src/main/java/javax activationapi/src/main/java/
%pom_add_dep com.sun.activation:javax.activation:%{version}:provided activationapi
install -Dpm 0644 %{SOURCE1} activation/src/main/resources/META-INF/MANIFEST.MF
install -Dpm 0644 %{SOURCE2} activationapi/src/main/resources/META-INF/MANIFEST.MF
for module in activation activationapi; do
    install -Dpm 0644 LICENSE.txt "$module/src/main/resources/META-INF/LICENSE.txt"
done

%mvn_package javax.activation:javax.activation-api api

%check
jar tf activation/target/javax.activation.jar \
    | grep -Fx 'javax/activation/DataHandler.class'
jar tf activation/target/javax.activation.jar \
    | grep -Fx 'com/sun/activation/registries/MailcapFile.class'
jar tf activationapi/target/javax.activation-api.jar \
    | grep -Fx 'javax/activation/DataHandler.class'

%files -f .mfiles
%license LICENSE.txt

%files api -f .mfiles-api
%license LICENSE.txt

%changelog
%autochangelog
