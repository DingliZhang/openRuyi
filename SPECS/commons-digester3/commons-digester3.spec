# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-digester3
Version:        3.2
Release:        %autorelease
Summary:        Map XML structures to Java objects
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://commons.apache.org/proper/commons-digester/
VCS:            git:https://github.com/apache/commons-digester.git
#!RemoteAsset:  sha256:73fa7a8d3f0e39fbffae46cbd47cbf788c0a573e510a601928aa16ea1a0a6c0e
Source0:        https://archive.apache.org/dist/commons/digester/source/%{name}-%{version}-src.tar.gz
# Keep the upstream with-deps classifier with the installed Maven Shade Plugin.
Patch2000:      2000-use-distribution-shade-plugin.patch
Patch2001:      2001-resolve-atom-test-dtd-offline.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(cglib:cglib)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
Commons Digester creates Java objects from XML by applying rules to matched
elements. It provides binding through Java code, annotations, and XML rules.

%prep
%autosetup -N -n %{name}-%{version}-src
sed -i 's/\r$//' pom.xml
%autopatch -p1
%mvn_package :commons-digester3:jar:with-deps:
# Use the upstream 3.0 DTD for the Atom namespace test.
install -Dpm 0644 src/site/resources/dtds/digester-rules-3.0.dtd \
    src/test/resources/org/apache/commons/digester3/xmlrules/digester-rules-3.0.dtd

%build -a
install -Dpm 0644 src/main/assembly/LICENSE-with-deps.txt target/shaded/META-INF/LICENSE.txt
install -Dpm 0644 src/main/assembly/NOTICE-with-deps.txt target/shaded/META-INF/NOTICE.txt
install -pm 0644 %{_licensedir}/objectweb-asm/LICENSE.txt target/shaded/META-INF/LICENSE-ASM.txt
install -pm 0644 %{_licensedir}/commons-beanutils/NOTICE.txt target/shaded/META-INF/NOTICE-BeanUtils.txt
install -pm 0644 %{_licensedir}/apache-commons-logging/NOTICE.txt target/shaded/META-INF/NOTICE-Logging.txt
jar --update --file target/%{name}-%{version}-with-deps.jar -C target/shaded META-INF

%check
jar tf target/%{name}-%{version}-with-deps.jar > with-deps-entries
grep -Fx 'org/apache/commons/digester3/internal/asm/ClassVisitor.class' with-deps-entries
grep -Fx 'org/apache/commons/digester3/internal/cglib/proxy/Enhancer.class' with-deps-entries
grep -Fx 'org/apache/commons/digester3/xmlrules/digester-rules.dtd' with-deps-entries

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt target/shaded/META-INF/{LICENSE-ASM.txt,NOTICE-BeanUtils.txt,NOTICE-Logging.txt}

%changelog
%autochangelog
