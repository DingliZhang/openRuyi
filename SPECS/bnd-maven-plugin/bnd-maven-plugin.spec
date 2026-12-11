# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global libg aQute.libg
%global bndutil biz.aQute.bnd.util
%global bndlib biz.aQute.bndlib
%global repository biz.aQute.repository
%global resolver biz.aQute.resolve
%global mavenlib biz.aQute.bnd.maven

Name:           bnd-maven-plugin
Version:        6.4.0
Release:        %autorelease
Summary:        Maven plugin for producing OSGi bundle artifacts
License:        Apache-2.0 OR EPL-2.0
URL:            https://bnd.bndtools.org/
VCS:            git:https://github.com/bndtools/bnd.git
#!RemoteAsset:  sha256:8f2aff73529855c876b9468d75f3c065f8ba32967f856d0ef19fff2bcd1568de
Source0:        https://codeload.github.com/bndtools/bnd/tar.gz/refs/tags/%{version}#/bnd-%{version}.tar.gz
#!RemoteAsset:  sha256:86be97adf59d19c000c5bac8c77f2fa2f84fa082d608c7ad2d07a007dce76160
Source1:        https://tukaani.org/xz/xz-java-1.8.zip
#!RemoteAsset:  sha256:1c7aa21e17442f8c03c0c5bf48b725fb5eaaa16404d4832aa25589148d95119c
Source2:        https://archive.apache.org/dist/felix/org.apache.felix.resolver-2.0.0-source-release.zip
Source3:        bnd-reactor.pom
Source4:        components.xml
#!RemoteAsset:  sha256:a322e331951b36b6be6dc0ba4f4a4ab3f6071a314a0ac529fab88cc11c883a9a
Source5:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{libg}/%{version}/%{libg}-%{version}-sources.jar
#!RemoteAsset:  sha256:22c8a012ec1f48f5277e0be9d66622e04b8938384cbc3593bed24992eedd8b85
Source6:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{libg}/%{version}/%{libg}-%{version}.pom
Source7:        %{libg}.mf
#!RemoteAsset:  sha256:042d9017a6131d2f8b9139eee8e344a028076ec921b30e1b8aa49791efecb414
Source8:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndutil}/%{version}/%{bndutil}-%{version}-sources.jar
#!RemoteAsset:  sha256:a3d41f93035f16f49a8b5005acd3d096b7f32686a051530d9a18aecd3db90c21
Source9:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndutil}/%{version}/%{bndutil}-%{version}.pom
Source10:        %{bndutil}.mf
#!RemoteAsset:  sha256:ef5bce1a5b6c050772a6a107e68b94a743d23b54e13b491f7ea40be3e5161686
Source11:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndlib}/%{version}/%{bndlib}-%{version}-sources.jar
#!RemoteAsset:  sha256:ea393bc8b5383c7161bbe5e3aaa8cfbd00b36644751a223855a4c9004ba6ad9c
Source12:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{bndlib}/%{version}/%{bndlib}-%{version}.pom
Source13:        %{bndlib}.mf
#!RemoteAsset:  sha256:7b031b08c9901d8d127131996f3403e86d596e63cca5e7616704b170fdc5f000
Source14:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{repository}/%{version}/%{repository}-%{version}-sources.jar
#!RemoteAsset:  sha256:fbeb2548dfa8dedb4b2ed0705aeeaf226a9bae20eb0f025dc47b8a6f7eba897a
Source15:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{repository}/%{version}/%{repository}-%{version}.pom
Source16:        %{repository}.mf
#!RemoteAsset:  sha256:9844988003a25bc6aba6c3fbab18466c81de27f5be7912636c6c4b9cdb7bbd39
Source17:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{resolver}/%{version}/%{resolver}-%{version}-sources.jar
#!RemoteAsset:  sha256:dbdd16837d3b33e9348bff4a85380fba279ee146a9cc023a0a1f739b6cb4158e
Source18:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{resolver}/%{version}/%{resolver}-%{version}.pom
Source19:        %{resolver}.mf
#!RemoteAsset:  sha256:42ef0b19998643be1e65a476a9c83adad98fa312c5551a6d3a5b23695e855287
Source20:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{mavenlib}/%{version}/%{mavenlib}-%{version}-sources.jar
#!RemoteAsset:  sha256:4357d27967069dd4be5305c3b1aced0c133a7428f2104f7df5ff34be06974ba4
Source21:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{mavenlib}/%{version}/%{mavenlib}-%{version}.pom
Source22:        %{mavenlib}.mf
#!RemoteAsset:  sha256:c3f3b024cdefb71162051b166c2294ce7aa47c8042451fc82d2762d4da8044ca
Source23:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{name}/%{version}/%{name}-%{version}-sources.jar
#!RemoteAsset:  sha256:8a025f6346b492612c77b774df258aba208b7ce756c948fdabff37408cdd2f69
Source24:        https://maven.aliyun.com/repository/central/biz/aQute/bnd/%{name}/%{version}/%{name}-%{version}.pom
Source25:        %{name}.mf
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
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
BuildRequires:  unzip

%description
The Bnd Maven Plugin analyzes project classes and dependencies to
generate OSGi bundle metadata and package main and test bundles.

%package runtime
Summary:        Bnd libraries used by the Bnd Maven Plugin
License:        (Apache-2.0 OR EPL-2.0) AND Apache-2.0 AND LicenseRef-Public-Domain

%description runtime
Versioned Bnd libraries for bundle building, repository management,
resolution, and Maven integration.

%prep
%autosetup -c -T
install -d upstream
tar -xf %{SOURCE0} -C upstream --strip-components=1 \
    bnd-%{version}/LICENSE \
    bnd-%{version}/%{bndlib}/img \
    bnd-%{version}/%{bndlib}/readme.md \
    bnd-%{version}/%{bndlib}/src \
    bnd-%{version}/%{libg}/src \
    bnd-%{version}/maven/%{name}/src/main/resources

# Each release source archive has the source set for its corresponding
# artifact, including the conditional and embedded packages.
for module in %{libg} %{bndutil} %{bndlib} %{repository} %{resolver} %{mavenlib} %{name}; do
    install -d "$module/src/main/java" "$module/src/main/resources"
    unzip -q "%{_sourcedir}/$module-%{version}-sources.jar" \
        -d "$module/src/main/java" -x 'META-INF/*'
    cp -p "%{_sourcedir}/$module-%{version}.pom" "$module/pom.xml"
    cp -p "%{_sourcedir}/$module.mf" "$module/bundle.mf"
    %pom_add_plugin :maven-jar-plugin "$module" '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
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

# Build the private XZ classes from the matching upstream release source
# in place of the Orbit snapshot artifact used by the Bnd workspace.
unzip -q %{SOURCE1} COPYING 'src/org/tukaani/xz/*' -d xz-upstream
cp -pr xz-upstream/src/org %{repository}/src/main/java/
%pom_remove_dep org.eclipse.orbit.bundles:org.tukaani.xz %{repository}

# The resolver source archive already includes the private Felix classes.
# Preserve their package version and Apache notices from the same release.
unzip -q %{SOURCE2} '*/LICENSE' '*/NOTICE' '*/src/main/resources/org/apache/felix/resolver/reason/packageinfo' -d felix-upstream
install -Dpm 0644 felix-upstream/org.apache.felix.resolver-2.0.0/src/main/resources/org/apache/felix/resolver/reason/packageinfo \
    %{resolver}/src/main/resources/org/apache/felix/resolver/reason/packageinfo

cp -p felix-upstream/org.apache.felix.resolver-2.0.0/LICENSE felix-upstream/FELIX-LICENSE
cp -p felix-upstream/org.apache.felix.resolver-2.0.0/NOTICE felix-upstream/FELIX-NOTICE

# Compile the inlined Libg constants and the released Bndlib annotations.
for module in %{bndlib} %{repository} %{resolver} %{mavenlib}; do
    %pom_add_dep biz.aQute.bnd:%{libg}:%{version}:provided "$module"
done
%pom_add_dep org.osgi:org.osgi.service.serviceloader:1.0.0:provided %{bndlib}
%pom_change_dep org.eclipse.aether:aether-api org.apache.maven.resolver:maven-resolver-api:1.9.22:compile %{mavenlib}

# Keep the lifecycle participant registered for <extensions>true</extensions>.
cp -pr upstream/maven/%{name}/src/main/resources/. %{name}/src/main/resources/
install -Dpm 0644 %{SOURCE4} %{name}/src/main/resources/META-INF/plexus/components.xml
%pom_add_dep org.codehaus.plexus:plexus-component-annotations:2.2.0:provided %{name}
%pom_add_plugin :maven-plugin-plugin %{name} '<configuration><goalPrefix>bnd</goalPrefix></configuration>'

cp -p %{SOURCE3} pom.xml
%mvn_package :bnd-reactor __noinstall
for module in %{libg} %{bndutil} %{bndlib} %{repository} %{resolver} %{mavenlib}; do
    %mvn_package "biz.aQute.bnd:$module" runtime
done
# Keep the 6.3.1 libraries selected by Apache Felix available as the default.
%mvn_compat_version biz.aQute.bnd:%{libg} %{version}
%mvn_compat_version biz.aQute.bnd:%{bndutil} %{version}
%mvn_compat_version biz.aQute.bnd:%{bndlib} %{version}

%check
pluginjar=%{name}/target/%{name}-%{version}.jar
unzip -p "$pluginjar" META-INF/maven/plugin.xml > %{name}/target/plugin.xml
for goal in bnd-process bnd-process-tests help jar test-jar; do
    grep -F "<goal>$goal</goal>" %{name}/target/plugin.xml
done
jar tf "$pluginjar" > %{name}/target/jar-contents
grep -Fx META-INF/plexus/components.xml %{name}/target/jar-contents
grep -Fx META-INF/maven/biz.aQute.bnd/%{name}/plugin-help.xml %{name}/target/jar-contents
jar tf %{repository}/target/%{repository}-%{version}.jar > %{repository}/target/jar-contents
grep -Fx org/tukaani/xz/XZInputStream.class %{repository}/target/jar-contents
jar tf %{resolver}/target/%{resolver}-%{version}.jar > %{resolver}/target/jar-contents
grep -Fx org/apache/felix/resolver/ResolverImpl.class %{resolver}/target/jar-contents

%files -f .mfiles
%license upstream/LICENSE

%files runtime -f .mfiles-runtime
%license upstream/LICENSE xz-upstream/COPYING
%license felix-upstream/FELIX-LICENSE
%license felix-upstream/FELIX-NOTICE

%changelog
%autochangelog
