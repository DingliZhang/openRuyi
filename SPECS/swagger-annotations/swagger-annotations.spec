# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
Name:           swagger-annotations
Version:        2.2.41
Release:        %autorelease
Summary:        Swagger OpenAPI annotations
License:        Apache-2.0
URL:            https://github.com/swagger-api/swagger-core
VCS:            git:https://github.com/swagger-api/swagger-core.git
#!RemoteAsset:  sha256:6b639078731d57553ab50f90ab07138367bed821be8b8ab636167f342f980a99
Source0:        https://maven.aliyun.com/repository/central/io/swagger/core/v3/swagger-annotations/%{version}/swagger-annotations-%{version}-sources.jar
Source1:        LICENSE
Source2:        swagger-annotations.pom
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Swagger OpenAPI annotations used by REST API models.
%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
%build
install -d target/classes
find io -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/swagger-annotations.jar -C target/classes .
%mvn_artifact %{SOURCE2} target/swagger-annotations.jar
%install
%mvn_install
%check
jar tf target/swagger-annotations.jar | grep -Fx 'io/swagger/v3/oas/annotations/media/Schema.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
