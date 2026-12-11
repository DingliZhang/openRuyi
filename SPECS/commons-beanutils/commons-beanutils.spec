# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-beanutils
Version:        1.11.0
Release:        %autorelease
Summary:        Reflection and property access for JavaBeans
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-beanutils/
VCS:            git:https://github.com/apache/commons-beanutils.git
#!RemoteAsset:  sha256:28cace1c5f454f6b17bc7d0175aab79fe85799b4fd56b16bb4683dabd2c84cc7
Source0:        https://archive.apache.org/dist/commons/beanutils/source/%{name}-%{version}-src.tar.gz
# Match the module names exposed by the installed Commons dependencies.
Source1:        module-info.java
# Resolve the collection test library and use the distribution Maven tools.
Patch2000:      2000-build-with-distribution-maven.patch
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildRequires:  maven-local
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-collections:commons-collections::tests:)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.vintage:junit-vintage-engine)

%description
Commons BeanUtils provides indexed, mapped, and nested property access, typed
conversion and reflection helpers for JavaBeans and dynamic beans.

%prep
%autosetup -N -n %{name}-%{version}-src
sed -i 's/\r$//' pom.xml
%autopatch -p1
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

%build -a
module_path=$(xmvn-resolve -c commons-collections:commons-collections commons-logging:commons-logging)
install -d target/jpms/META-INF/versions/9
javac --release 9 --module-version %{version} --module-path "$module_path" \
    --patch-module org.apache.commons.beanutils=target/classes \
    -d target/jpms/META-INF/versions/9 %{SOURCE1}
jar --update --file target/%{name}-%{version}.jar -C target/jpms META-INF/versions/9/module-info.class

%check
jar --describe-module --file target/%{name}-%{version}.jar --release 9 | grep -F 'org.apache.commons.beanutils@'

%files -f .mfiles
%doc README.md RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
