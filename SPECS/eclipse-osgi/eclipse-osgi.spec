# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global tag R4_42

Name:           eclipse-osgi
Version:        3.25.0
Release:        %autorelease
Summary:        Eclipse Equinox OSGi framework and system bundle
License:        EPL-2.0 AND Apache-2.0
URL:            https://github.com/eclipse-equinox/equinox
VCS:            git:https://github.com/eclipse-equinox/equinox.git
#!RemoteAsset:  sha256:4a99e47ebb2ed92c2227ccc466ed1e73c23fe4ace367b9a5c1248cc18bddd9e5
Source0:        https://codeload.github.com/eclipse-equinox/equinox/tar.gz/refs/tags/%{tag}#/equinox-%{tag}.tar.gz
#!RemoteAsset:  sha256:43ebea3d3b7a25ed93f4581a8eaca142dea2c4428e8ccb4c45f8d02a2268c85a
Source1:        https://maven.aliyun.com/repository/central/org/eclipse/platform/org.eclipse.osgi/%{version}/org.eclipse.osgi-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:osgi.annotation)

%description
Equinox provides the Eclipse OSGi runtime, bundle resolver, service
registry and manifest utilities. The system bundle includes the OSGi
framework interfaces and the Apache Felix resolver.

%prep
%autosetup -n equinox-%{tag}
cd bundles/org.eclipse.osgi
# The OpenJ9 shared class cache hook depends on a VM-specific stub JAR.
rm osgi/j9stubs.jar
rm -r container/src/org/eclipse/osgi/internal/cds
sed -i '/CDSHookConfigurator/d' container/src/org/eclipse/osgi/internal/hookregistry/HookRegistry.java
# PDE consumes this source annotation when checking the Eclipse API.
sed -i '/^import org.eclipse.pde.api.tools.annotations.NoImplement;/d; /^@NoImplement$/d' \
    supplement/src/org/eclipse/osgi/report/resolution/ResolutionReport.java
sed -i 's/^Bundle-Version: %{version}[.]qualifier$/Bundle-Version: %{version}/' META-INF/MANIFEST.MF

%build
cd bundles/org.eclipse.osgi
mkdir classes
for tree in osgi felix supplement container; do
    (
        cd "$tree/src"
        find . -type f ! -name '*.java' ! -name '*.html' -exec cp --parents -t ../../classes {} +
    )
done
find osgi/src felix/src supplement/src container/src -name '*.java' | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -classpath "$(xmvn-resolve org.osgi:osgi.annotation)" -d classes @sources
cp -pr .options about.html systembundle.properties *.profile profile.list plugin.xml META-INF classes/
rm classes/META-INF/MANIFEST.MF
jar --create --file org.eclipse.osgi.jar --manifest META-INF/MANIFEST.MF -C classes .
cd ../..
%mvn_artifact %{SOURCE1} bundles/org.eclipse.osgi/org.eclipse.osgi.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md bundles/org.eclipse.osgi/about.html
%license LICENSE NOTICE bundles/org.eclipse.osgi/container/src/about_files/LICENSE-2.0.txt

%changelog
%autochangelog
