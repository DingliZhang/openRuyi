# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-beanutils
Version:        1.9.4
Release:        %autorelease
Summary:        Apache Commons BeanUtils
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-beanutils/
#!RemoteAsset:  sha256:132c9cee7ad5045766b76e17cbf23293c873d55f041fabf0e2c3d2168efce696
Source0:        https://maven.aliyun.com/repository/central/commons-beanutils/commons-beanutils/%{version}/commons-beanutils-%{version}-sources.jar
Source1:        commons-beanutils.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-logging:commons-logging)

%description
Apache Commons BeanUtils built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
if test -f META-INF/LICENSE.txt; then cp -p META-INF/LICENSE.txt LICENSE; elif test -f META-INF/LICENSE; then cp -p META-INF/LICENSE LICENSE; else cp -p META-INF/LICENSE.txt LICENSE; fi



%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
CP="$(xmvn-resolve commons-collections:commons-collections):$(xmvn-resolve commons-logging:commons-logging)"
javac --release 8 -encoding UTF-8 -cp "$CP" -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/commons-beanutils.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/commons-beanutils.jar

%install
%mvn_install

%check
jar tf target/commons-beanutils.jar | grep -Fx 'org/apache/commons/beanutils/BeanUtilsBean.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
