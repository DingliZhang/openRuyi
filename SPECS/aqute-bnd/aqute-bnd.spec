# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global libg aQute.libg
%global bndutil biz.aQute.bnd.util
%global bndant biz.aQute.bnd.ant
%global bndlib biz.aQute.bndlib
%global repository biz.aQute.repository
%global resolver biz.aQute.resolve
%global mavenlib biz.aQute.bnd.maven

Name:           aqute-bnd
Version:        7.5.0
Release:        %autorelease
Summary:        OSGi bundle tools and Maven integration
License:        Apache-2.0 OR EPL-2.0
URL:            https://bnd.bndtools.org/
VCS:            git:https://github.com/bndtools/bnd.git
#!RemoteAsset:  sha256:bdfab226f5aa1052f3cf375082c807ed0bc07694429b6bcc4bc05a05c6b3c6a1
Source0:        https://codeload.github.com/bndtools/bnd/tar.gz/refs/tags/%{version}#/bnd-%{version}.tar.gz
#!RemoteAsset:  sha256:05e22101086ecb01acfa5a48ca039d2f5d7010c3d3750b7fc19d12166fda5f17
Source1:        https://tukaani.org/xz/xz-java-1.13.zip
#!RemoteAsset:  sha256:7b40a3d04e40cfc8fc6b23f507bfe64618725978831c05a3395a77b48a256dff
Source2:        https://archive.apache.org/dist/felix/org.apache.felix.resolver-2.0.4-source-release.zip
Source3:        bnd-reactor.pom
Source4:        components.xml
#!RemoteAsset:  sha256:3789251553248c6a8779b183c27a6f0dfe50591743718482a590192ccae47951
Source6:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{libg}/%{version}/%{libg}-%{version}.pom
Source7:        %{libg}.mf
#!RemoteAsset:  sha256:34a24734d62516397d6f3c8532660909ddb38d764b6f972b5091e58505d54046
Source9:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndutil}/%{version}/%{bndutil}-%{version}.pom
Source10:       %{bndutil}.mf
#!RemoteAsset:  sha256:d37156a5348615764335d88f4a340f0b54038e1d86d4f18d0cbcdd78b73d5a36
Source12:       https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndlib}/%{version}/%{bndlib}-%{version}.pom
Source13:       %{bndlib}.mf
#!RemoteAsset:  sha256:2e25d2a3ac57bdc4863a1a4c56720e535d02fdcea741daf59195098d622c8be3
Source15:       https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{repository}/%{version}/%{repository}-%{version}.pom
Source16:       %{repository}.mf
#!RemoteAsset:  sha256:40dd0fecb1a5827214263b423402478a6cf214c55208a05724443d5598165548
Source18:       https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{resolver}/%{version}/%{resolver}-%{version}.pom
Source19:       %{resolver}.mf
#!RemoteAsset:  sha256:7e9dfe092f340e013720b0171972b6567259d88624792a778dfda7376f35e55d
Source21:       https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{mavenlib}/%{version}/%{mavenlib}-%{version}.pom
Source22:       %{mavenlib}.mf
#!RemoteAsset:  sha256:11c526adfdb78e1f3175734c24108e2959d8d31b2596379dae176d8d310b54e7
Source24:       https://maven.aliyun.com/repository/central/biz/aQute/bnd/bnd-maven-plugin/%{version}/bnd-maven-plugin-%{version}.pom
Source25:       bnd-maven-plugin.mf
#!RemoteAsset:  sha256:17ee4c705e04d18415703777dd4924360853251a835a33ac7d56dea5ea1f7bf7
Source26:       https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndant}/%{version}/%{bndant}-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=17
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.resolver)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.shared:maven-mapping)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.apache.maven:maven-repository-metadata)
BuildRequires:  mvn(org.apache.maven:maven-settings)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.jdt:org.eclipse.jdt.annotation)
BuildRequires:  mvn(org.osgi:org.osgi.dto)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.contract)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.extender)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.implementation)
BuildRequires:  mvn(org.osgi:org.osgi.namespace.service)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.service.coordinator)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.service.metatype.annotations)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.service.resolver)
BuildRequires:  mvn(org.osgi:org.osgi.service.serviceloader)
BuildRequires:  mvn(org.osgi:org.osgi.util.function)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.plexus:plexus-build-api)
BuildRequires:  tar
BuildRequires:  unzip

%description
Bnd builds and analyzes OSGi bundles. The Maven plugin and the Felix
tools use the same Bnd libraries.

%package -n aqute-bndlib
Summary:        OSGi bundle builder and analyzer

%description -n aqute-bndlib
Bndlib builds, analyzes and compares OSGi bundles. It provides the builder,
class analyzer, resolver interfaces and baseline comparison used by tools
such as the Apache Felix Maven Bundle Plugin.

%package -n aqute-bndlib-libg
Summary:        General utilities used when building Bnd

%description -n aqute-bndlib-libg
The aQute.libg library provides the shared support classes used by Bnd.

%package -n aqute-bndlib-util
Summary:        Utility library used by Bnd

%description -n aqute-bndlib-util
Common utility classes shared by the Bnd tools.

%package -n aqute-bnd-ant
Summary:        Apache Ant tasks for Bnd

%description -n aqute-bnd-ant
The Bnd tasks for Apache Ant analyze Java classes and create OSGi
bundle manifests as part of an Ant build.

%package -n bnd-maven-plugin
Summary:        Maven plugin for producing OSGi bundle artifacts

%description -n bnd-maven-plugin
The Bnd Maven Plugin analyzes project classes and dependencies to
generate OSGi bundle metadata and package main and test bundles.

%package -n bnd-maven-plugin-runtime
Summary:        Bnd libraries used by the Bnd Maven Plugin
License:        (Apache-2.0 OR EPL-2.0) AND Apache-2.0 AND 0BSD

%description -n bnd-maven-plugin-runtime
Bnd libraries for repository management,
resolution, and Maven integration.

%prep
%autosetup -c -T
install -d upstream
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    bnd-%{version}/LICENSE \
    bnd-%{version}/%{bndant}/src \
    bnd-%{version}/%{bndlib}/img \
    bnd-%{version}/%{bndlib}/readme.md \
    bnd-%{version}/biz.aQute.bnd.annotation/src \
    bnd-%{version}/%{libg}/src \
    bnd-%{version}/%{bndutil}/src \
    bnd-%{version}/%{bndlib}/src \
    bnd-%{version}/%{repository}/src \
    bnd-%{version}/%{resolver}/src \
    bnd-%{version}/%{mavenlib}/src \
    bnd-%{version}/maven-plugins/bnd-maven-plugin/src/main

# Use the release bundle headers to select the private Libg and annotation packages.
for module in %{libg} %{bndutil} %{bndlib} %{repository} %{resolver} %{mavenlib}; do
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

install -d %{bndant}/src/main/resources
cp -a upstream/%{bndant}/src %{bndant}/src/main/java
cp -p %{SOURCE26} %{bndant}/pom.xml
(
    cd upstream/%{bndant}/src
    find . -type f ! -name '*.java' -exec cp --parents -t ../../../%{bndant}/src/main/resources {} +
)
%pom_add_dep biz.aQute.bnd:%{libg}:%{version} %{bndant}

install -d bnd-maven-plugin/src/main
cp -a upstream/maven-plugins/bnd-maven-plugin/src/main/java bnd-maven-plugin/src/main/
for module in %{libg} %{bndutil} %{bndlib} %{repository} %{resolver} %{mavenlib} bnd-maven-plugin; do
    cp -p "%{_sourcedir}/$module-%{version}.pom" "$module/pom.xml"
    cp -p "%{_sourcedir}/$module.mf" "$module/bundle.mf"
    %pom_add_plugin :maven-jar-plugin "$module" '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
done

# Build the private resolver implementation from its Apache source release.
unzip -q %{SOURCE2} '*/LICENSE' '*/NOTICE' '*/src/main/java/org/apache/*' \
    '*/src/main/resources/org/apache/felix/resolver/reason/packageinfo' -d felix-upstream
cp -a felix-upstream/org.apache.felix.resolver-2.0.4/src/main/java/org %{resolver}/src/main/java/

for module in %{libg} %{bndlib}; do
    resources="$PWD/$module/src/main/resources"
    (
        cd "upstream/$module/src"
        find . -type f ! -name '*.java' -exec cp --parents -t "$resources" {} +
    )
done
resources="$PWD/%{bndlib}/src/main/resources"
cp -pr upstream/%{bndlib}/img upstream/%{bndlib}/readme.md upstream/LICENSE "$resources/"
bundle_version=$(sed -n 's/^Bundle-Version: //p' %{bndlib}/bundle.mf)
test -n "$bundle_version"
sed -i 's/[$]{Bundle-Version}/'"$bundle_version"'/g' \
    "$resources/aQute/bnd/osgi/bnd.info" "$resources/readme.md"

for module in %{libg} %{bndutil} %{bndlib} %{repository} %{resolver} %{mavenlib}; do
    install -d "$module/src/main/resources/OSGI-OPT/src"
    cp -pr "$module/src/main/java/." "$module/src/main/resources/OSGI-OPT/src/"
    (
        cd "$module/src/main/java"
        find . -name packageinfo -exec cp --parents -t ../resources {} +
    )
done

# Build the private XZ classes from the same source as xz-java.
unzip -q %{SOURCE1} COPYING 'src/org/tukaani/xz/*' -d xz-upstream
cp -pr xz-upstream/src/org %{repository}/src/main/java/

install -Dpm 0644 felix-upstream/org.apache.felix.resolver-2.0.4/src/main/resources/org/apache/felix/resolver/reason/packageinfo \
    %{resolver}/src/main/resources/org/apache/felix/resolver/reason/packageinfo

cp -p felix-upstream/org.apache.felix.resolver-2.0.4/LICENSE felix-upstream/FELIX-LICENSE
cp -p felix-upstream/org.apache.felix.resolver-2.0.4/NOTICE felix-upstream/FELIX-NOTICE

# Compile the inlined Libg constants and the released Bndlib annotations.
%pom_add_dep org.eclipse.jdt:org.eclipse.jdt.annotation::provided %{libg} %{bndlib}
for module in %{bndlib} %{repository} %{resolver} %{mavenlib}; do
    %pom_add_dep biz.aQute.bnd:%{libg}:%{version}:provided "$module"
done
%pom_change_dep org.eclipse.aether:aether-api org.apache.maven.resolver:maven-resolver-api:any:compile %{mavenlib}

# Keep the lifecycle participant registered for <extensions>true</extensions>.
cp -pr upstream/maven-plugins/bnd-maven-plugin/src/main/resources/. bnd-maven-plugin/src/main/resources/
install -Dpm 0644 %{SOURCE4} bnd-maven-plugin/src/main/resources/META-INF/plexus/components.xml
%pom_add_dep org.codehaus.plexus:plexus-component-annotations::provided bnd-maven-plugin
%pom_add_plugin :maven-plugin-plugin bnd-maven-plugin '<configuration><goalPrefix>bnd</goalPrefix></configuration><executions><execution><id>generate-helpmojo</id><goals><goal>helpmojo</goal></goals></execution></executions>'

cp -p %{SOURCE3} pom.xml
%mvn_package :bnd-reactor __noinstall
%mvn_package :%{bndant} ant
%mvn_file :%{bndant} aqute-bnd-ant/%{bndant}
%mvn_package :%{libg} libg
%mvn_package :%{bndutil} util
%mvn_package :%{bndlib} bndlib
for module in %{libg} %{bndutil} %{bndlib}; do
    %mvn_file "biz.aQute.bnd:$module" "aqute-bndlib/$module"
done
for module in %{repository} %{resolver} %{mavenlib}; do
    %mvn_package "biz.aQute.bnd:$module" runtime
    %mvn_file "biz.aQute.bnd:$module" "bnd-maven-plugin/$module"
done
%mvn_package :bnd-maven-plugin plugin
%mvn_file :bnd-maven-plugin bnd-maven-plugin/bnd-maven-plugin

%files -n aqute-bndlib -f .mfiles-bndlib
%doc upstream/%{bndlib}/readme.md
%license upstream/LICENSE

%files -n aqute-bndlib-libg -f .mfiles-libg
%license upstream/LICENSE

%files -n aqute-bndlib-util -f .mfiles-util
%license upstream/LICENSE

%files -n aqute-bnd-ant -f .mfiles-ant
%license upstream/LICENSE

%files -n bnd-maven-plugin -f .mfiles-plugin
%license upstream/LICENSE

%files -n bnd-maven-plugin-runtime -f .mfiles-runtime
%license upstream/LICENSE xz-upstream/COPYING
%license felix-upstream/FELIX-LICENSE
%license felix-upstream/FELIX-NOTICE

%changelog
%autochangelog
