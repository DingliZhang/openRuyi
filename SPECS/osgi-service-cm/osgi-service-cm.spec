# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-service-cm
Version:        1.5.0
Release:        %autorelease
Summary:        OSGi Configuration Admin service API
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:7b991dab1c5f4d2ffcae12800e23a0b7efc3238f91989dd06fc4a726c2a52e38
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r6-cmpn-spec-final#/osgi-r6-cmpn-spec-final.tar.gz
#!RemoteAsset:  sha256:138f758db02fb96705c1e28f229f936ad41c88284b95e2d03e1126a6f0508c4a
Source1:        https://maven.aliyun.com/repository/central/org/osgi/org.osgi.service.cm/%{version}/org.osgi.service.cm-%{version}.pom
Source2:        osgi-service-cm.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
The Configuration Admin API allows OSGi bundles to publish, retrieve and
apply configuration managed by the OSGi framework.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-r6-cmpn-spec-final/org.osgi.service.cm/src/org/osgi \
    osgi-r6-cmpn-spec-final/osgi.companion/legal/jar/LICENSE \
    osgi-r6-cmpn-spec-final/osgi.companion/legal/jar/about.html
cp -a upstream/org.osgi.service.cm/src/org src/main/java/
(
    cd src/main/java
    find org -name packageinfo -exec cp --parents -t ../resources {} +
)
cp -p upstream/osgi.companion/legal/jar/LICENSE LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2015). All Rights Reserved./" \
    upstream/osgi.companion/legal/jar/about.html > about.html
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} bundle.mf

%pom_add_dep org.osgi:org.osgi.core::provided
%pom_add_dep org.osgi:osgi.annotation::provided
%pom_add_plugin :maven-jar-plugin . '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%files -f .mfiles
%doc about.html
%license LICENSE

%changelog
%autochangelog
