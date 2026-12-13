# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-core
Version:        6.0.0
Release:        %autorelease
Summary:        OSGi Core Release 6 APIs
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:65db7b4d26c5d736b50bce0a8919b5f16cf0322c6d1dfdb3cf83d68160e3800d
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/r6-core-spec-final#/osgi-r6-core-spec-final.tar.gz
#!RemoteAsset:  sha256:42a22743fb32df6543536f78add4fcfd2557c8af5d0bf0aff5ba9d7491cde350
Source1:        https://maven.aliyun.com/repository/central/org/osgi/org.osgi.core/%{version}/org.osgi.core-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
The OSGi Core APIs include framework interfaces, resource and wiring APIs,
and utilities for tracking bundles and services.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-r6-core-spec-final/org.osgi.dto/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.resource/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.framework/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.condpermadmin/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.packageadmin/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.permissionadmin/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.startlevel/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.service.url/src/org/osgi \
    osgi-r6-core-spec-final/org.osgi.util.tracker/src/org/osgi \
    osgi-r6-core-spec-final/osgi.companion/legal/LICENSE \
    osgi-r6-core-spec-final/osgi.companion/legal/about.html
for module in org.osgi.dto \
        org.osgi.resource \
        org.osgi.framework \
        org.osgi.service.condpermadmin \
        org.osgi.service.packageadmin \
        org.osgi.service.permissionadmin \
        org.osgi.service.startlevel \
        org.osgi.service.url \
        org.osgi.util.tracker; do
    cp -a "upstream/$module/src/org" src/main/java/
done
cp -p upstream/osgi.companion/legal/LICENSE LICENSE
sed "s/[$]{copyright[.]html}/Copyright \&copy; OSGi Alliance (2000, 2014). All Rights Reserved./" \
    upstream/osgi.companion/legal/about.html > about.html
install -Dpm 0644 LICENSE src/main/resources/META-INF/LICENSE
cp -p %{SOURCE1} pom.xml
# Package annotations record API versioning and are only needed at compile time.
%pom_add_dep org.osgi:osgi.annotation::provided

%files -f .mfiles
%doc about.html
%license LICENSE

%changelog
%autochangelog
