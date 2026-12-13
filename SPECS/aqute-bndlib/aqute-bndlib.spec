# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global libg aQute.libg
%global bndutil biz.aQute.bnd.util
%global bndlib biz.aQute.bndlib

Name:           aqute-bndlib
Version:        6.3.1
Release:        %autorelease
Summary:        Bnd library for building and analyzing OSGi bundles
License:        Apache-2.0 OR EPL-2.0
URL:            https://bnd.bndtools.org/
VCS:            git:https://github.com/bndtools/bnd.git
#!RemoteAsset:  sha256:b1b880e68a07bab6e9c303ed429b85b7830b71efecf731e8530262d426aedf01
Source0:        https://codeload.github.com/bndtools/bnd/tar.gz/refs/tags/%{version}#/bnd-%{version}.tar.gz
#!RemoteAsset:  sha256:8068baa4d2eac692e6e898f9590f155a6546bab3f00c1695e4232d8e05b625f2
Source2:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndutil}/%{version}/%{bndutil}-%{version}.pom
Source3:        %{bndutil}.mf
#!RemoteAsset:  sha256:40ef8b7eb6be1533f63388b63cf496b613bf85296faead47f9bb51bf33e7a4d2
Source5:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndlib}/%{version}/%{bndlib}-%{version}.pom
Source6:        %{bndlib}.mf
Source7:        bnd-reactor.pom
#!RemoteAsset:  sha256:703f10258b738b950e229c4760f60751e8d9f25cb3b5e3fc42480beafb91fef1
Source9:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{libg}/%{version}/%{libg}-%{version}.pom
Source10:        %{libg}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.osgi:org.osgi.dto)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.contract)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.extender)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.implementation)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.service)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.service.serviceloader)
BuildRequires:  mvn(org.osgi:org.osgi.util.function)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  tar

%description
Bndlib builds, analyzes and compares OSGi bundles. It provides the builder,
class analyzer, resolver interfaces and baseline comparison used by tools
such as the Apache Felix Maven Bundle Plugin.

%package libg
Summary:        General utilities used when building Bnd

%description libg
The aQute.libg library provides the shared support classes used by Bnd.

%package util
Summary:        Utility library used by Bnd

%description util
Common utility classes shared by the Bnd tools.

%prep
%autosetup -c -T
install -d upstream
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    bnd-%{version}/LICENSE \
    bnd-%{version}/%{bndlib}/img \
    bnd-%{version}/%{bndlib}/readme.md \
    bnd-%{version}/biz.aQute.bnd.annotation/src \
    bnd-%{version}/%{libg}/src \
    bnd-%{version}/%{bndutil}/src \
    bnd-%{version}/%{bndlib}/src

# Use the release bundle headers to select the private Libg and annotation packages.
for module in %{libg} %{bndutil} %{bndlib}; do
    dest="$PWD/$module/src/main/java"
    install -d "$dest" "$module/src/main/resources/OSGI-OPT/src"
    cp -a "upstream/$module/src/." "$dest/"
    if test "$module" = "%{libg}"; then
        continue
    fi
    sed -z 's/\r\?\n //g' "%{_sourcedir}/$module.mf" |
        sed -nE 's/^(Private|Export)-Package: //p' |
        sed -E 's/"[^"]*"//g' | tr ',' '\n' | cut -d ';' -f 1 | tr '.' '/' |
        while read -r package; do
            for src in upstream/%{libg}/src upstream/biz.aQute.bnd.annotation/src; do
                if test -d "$src/$package"; then
                    install -d "$dest/$package"
                    find "$src/$package" -maxdepth 1 -type f -exec cp -p -t "$dest/$package" {} +
                fi
            done
        done
done

for module in %{libg} %{bndlib}; do
    resources="$PWD/$module/src/main/resources"
    (
        cd "upstream/$module/src"
        find . -type f ! -name '*.java' -exec cp --parents -t "$resources" {} +
    )
done
resources="$PWD/%{bndlib}/src/main/resources"
cp -pr upstream/%{bndlib}/img upstream/%{bndlib}/readme.md upstream/LICENSE "$resources/"
bundle_version=$(sed -n 's/^Bundle-Version: //p' %{SOURCE6})
test -n "$bundle_version"
sed -i 's/[$]{Bundle-Version}/'"$bundle_version"'/g' \
    "$resources/aQute/bnd/osgi/bnd.info" "$resources/readme.md"

for module in %{libg} %{bndutil} %{bndlib}; do
    cp -pr "$module/src/main/java/aQute" "$module/src/main/resources/OSGI-OPT/src/"
    (
        cd "$module/src/main/java"
        find aQute -name packageinfo -exec cp --parents -t ../resources {} +
    )
done

cp -p %{SOURCE9} %{libg}/pom.xml
cp -p %{SOURCE2} %{bndutil}/pom.xml
cp -p %{SOURCE5} %{bndlib}/pom.xml
cp -p %{SOURCE7} pom.xml

# The released Bndlib source includes annotations and inlines constants
# while compiling against Libg and the OSGi Service Loader namespace.
%pom_add_dep biz.aQute.bnd:%{libg}:%{version}:provided %{bndlib}
%pom_add_dep org.osgi:org.osgi.service.serviceloader::provided %{bndlib}

# Preserve the bundle wiring headers while building Bnd without an older Bnd.
cp -p %{SOURCE10} %{libg}/bundle.mf
cp -p %{SOURCE3} %{bndutil}/bundle.mf
cp -p %{SOURCE6} %{bndlib}/bundle.mf
%pom_add_plugin :maven-jar-plugin %{libg} '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
%pom_add_plugin :maven-jar-plugin %{bndutil} '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
%pom_add_plugin :maven-jar-plugin %{bndlib} '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'

%mvn_package :bnd-reactor __noinstall
%mvn_package :%{libg} libg
%mvn_package :%{bndutil} util

%files -f .mfiles
%doc upstream/%{bndlib}/readme.md
%license upstream/LICENSE

%files libg -f .mfiles-libg
%license upstream/LICENSE

%files util -f .mfiles-util
%license upstream/LICENSE

%changelog
%autochangelog
