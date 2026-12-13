# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           osgi-annotation
Version:        8.1.0
Release:        %autorelease
Summary:        OSGi bundle and versioning annotations
License:        Apache-2.0
URL:            https://www.osgi.org/
VCS:            git:https://github.com/osgi/osgi.git
#!RemoteAsset:  sha256:0f84e6e923c9de65aeb9c353a0fdf2a94fe8c54b741e84e5adc276388a06a06f
Source0:        https://codeload.github.com/osgi/osgi/tar.gz/refs/tags/8.0.0.1#/osgi-8.0.0.1.tar.gz
#!RemoteAsset:  sha256:229a7e0c6023e693e50b93bcd30e49d1cd10e519d9615e18696dd0ecfa1b9dd7
Source1:        https://maven.aliyun.com/repository/central/org/osgi/osgi.annotation/%{version}/osgi.annotation-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  tar

%description
The OSGi annotations record bundle requirements, capabilities, and package
versioning information in Java source files.

%prep
%autosetup -c -T
install -d upstream src/main/java src/main/resources
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    osgi-8.0.0.1/org.osgi.annotation.versioning/src/org/osgi \
    osgi-8.0.0.1/org.osgi.annotation.bundle/src/org/osgi \
    osgi-8.0.0.1/LICENSE \
    osgi-8.0.0.1/NOTICE
for module in org.osgi.annotation.versioning \
        org.osgi.annotation.bundle; do
    cp -a "upstream/$module/src/org" src/main/java/
done
install -Dpm 0644 upstream/LICENSE src/main/resources/META-INF/LICENSE
cp -p %{SOURCE1} pom.xml

%files -f .mfiles
%license src/main/resources/META-INF/LICENSE

%changelog
%autochangelog
