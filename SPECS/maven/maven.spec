# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# The normal Maven build environment loads these libraries through XMvn.
%bcond bootstrap 1
%global maven_home %{_datadir}/maven
%global resolver_version 2.0.27
%global slf4j_version 2.0.17

Name:           maven
Version:        3.10.3
Release:        %autorelease
Summary:        Apache Maven command-line build tool
License:        Apache-2.0 AND MIT
URL:            https://maven.apache.org/
VCS:            git:https://github.com/apache/maven.git
#!RemoteAsset:  sha256:cf71a9ef4510d09054a8e1d7f44f5d3ba75afc333554c09483882e11817cf895
Source0:        https://archive.apache.org/dist/maven/maven-3/%{version}/source/apache-maven-%{version}-src.tar.gz
#!RemoteAsset:  sha256:5df6cd5ba67fe4d874e6b6a10b67431efc8c56442a4dfda0a4c814fe007cc2a9
Source1:        https://codeload.github.com/qos-ch/slf4j/tar.gz/refs/tags/v_%{slf4j_version}#/slf4j-%{slf4j_version}.tar.gz
# The Maven 3 supplier uses implementation classes from maven-resolver-provider.
#!RemoteAsset:  sha256:98b433000e022a73394ef104178b90c8cb91487fdd0fae85e71e99420c409705
Source2:        https://archive.apache.org/dist/maven/resolver/maven-resolver-%{resolver_version}-source-release.zip
BuildArch:      noarch
# Fedora downstream patch to build without Logback on the compile classpath.
# https://src.fedoraproject.org/rpms/maven/blob/rawhide/f/0002-Invoke-logback-via-reflection.patch
Patch0:         2000-invoke-logback-via-reflection.patch

BuildRequires:  unzip
%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus) >= 1.1.2
# Resolver 2 adds the Apache transport and the Maven 3.10 provider API.
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-apache)
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.guava:failureaccess)
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.inject:guice)
BuildRequires:  mvn(commons-cli:commons-cli)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-impl)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-spi)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-file)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-apache)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-transport-wagon)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-file)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-http)
BuildRequires:  mvn(org.apache.maven.wagon:wagon-provider-api)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.codehaus.plexus:plexus-cipher)
BuildRequires:  mvn(org.codehaus.plexus:plexus-classworlds)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-annotations)
BuildRequires:  mvn(org.codehaus.plexus:plexus-component-metadata)
BuildRequires:  mvn(org.codehaus.plexus:plexus-interpolation)
BuildRequires:  mvn(org.codehaus.plexus:plexus-sec-dispatcher)
BuildRequires:  mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:jcl-over-slf4j:2)
BuildRequires:  mvn(org.slf4j:slf4j-api:2)
BuildRequires:  mvn(org.slf4j:slf4j-simple:2)
%endif
Requires:       coreutils
Requires:       java-devel
Requires:       %{name}-lib = %{version}-%{release}
Requires:       mvn(aopalliance:aopalliance)
Requires:       mvn(com.google.code.findbugs:jsr305)
Requires:       mvn(jakarta.inject:jakarta.inject-api)
Requires:       mvn(org.apache.maven.resolver:maven-resolver-connector-basic)
Requires:       mvn(org.apache.maven.resolver:maven-resolver-transport-file)
Requires:       mvn(org.apache.maven.resolver:maven-resolver-transport-apache)
Requires:       mvn(org.apache.maven.resolver:maven-resolver-transport-wagon)
Requires:       mvn(org.apache.maven.wagon:wagon-file)
Requires:       mvn(org.apache.maven.wagon:wagon-http)
Requires:       mvn(org.slf4j:jcl-over-slf4j:2)

%description
Apache Maven builds Java projects and resolves their dependencies from
the repositories configured in the project and user settings. This package
provides the mvn and mvnDebug commands and the system-wide settings.

%package lib
Summary:        Apache Maven core libraries
Provides:       bundled(slf4j) = %{slf4j_version}

%description lib
The core libraries of Apache Maven provide project models, plugin execution,
and dependency management for Java build tools.

%prep
%setup -q -n apache-maven-%{version} -a 1 -a 2
%autopatch -p1
# Offline builds do not activate the Apache staging repositories.
rm .mvn/maven.config
find . -name '*.jar' -not -path '*/test/*' -delete
find . -name '*.class' -delete

# Install the upstream launchers with system libraries instead of assembling
# a binary distribution containing private copies of all dependencies.
%pom_disable_module apache-maven
%pom_remove_plugin :maven-failsafe-plugin maven-artifact
%pom_xpath_set pom:properties/pom:slf4jVersion %{slf4j_version}
%pom_xpath_remove -f -r "pom:dependency[pom:scope='test']"

# Maven customizes SimpleLogger and supplies its own SimpleServiceProvider.
# Use the same sources as the upstream unpack step, from the SLF4J tag.
%pom_remove_plugin :maven-dependency-plugin maven-slf4j-provider
%pom_remove_plugin :build-helper-maven-plugin maven-slf4j-provider
slf4j=slf4j-v_%{slf4j_version}
cp -p "$slf4j"/slf4j-simple/src/main/java/org/slf4j/simple/{OutputChoice,SimpleLogger*}.java \
    maven-slf4j-provider/src/main/java/org/slf4j/simple/
cp -p "$slf4j/LICENSE.txt" LICENSE.slf4j

%pom_remove_dep -r :logback-classic
%pom_add_dep javax.annotation:javax.annotation-api::provided maven-core

# Leave release, documentation, and source formatting checks to upstream.
%pom_remove_plugin -r :maven-enforcer-plugin
%pom_remove_plugin -r :animal-sniffer-maven-plugin
%pom_remove_plugin -r :apache-rat-plugin
%pom_remove_plugin -r :maven-site-plugin
%pom_remove_plugin -r :buildnumber-maven-plugin

# Build the supplier with the provider it embeds, after Resolver core.
resolver=maven-resolver-%{resolver_version}
cp -p "$resolver/NOTICE" NOTICE.resolver
supplier=$resolver/maven-resolver-supplier-mvn3
%pom_xpath_set pom:properties/pom:maven3Version %{version} "$resolver"
%pom_remove_dep :jetty-bom "$resolver"
%pom_remove_plugin :bnd-maven-plugin "$resolver"
%pom_xpath_remove -f pom:manifestFile "$resolver"
%pom_remove_plugin :maven-enforcer-plugin "$supplier"
%pom_xpath_inject pom:modules "<module>$supplier</module>"

# Preserve the shared Maven API and the existing XMvn class path.
%mvn_package :::consumer: __noinstall
%mvn_package : lib
%mvn_alias :maven-resolver-supplier-mvn3 :maven-resolver-supplier
%mvn_file :{*} %{name}-lib/@1
%mvn_alias :maven-resolver-provider :maven-aether-provider

%build
%mvn_build -j -f -- -Dproject.build.sourceEncoding=UTF-8

%install
%mvn_install

# The user CLI uses Maven settings and the standard ClassWorlds layout.
# Keep the XMvn connector and the offline build configuration out of it.
home=%{buildroot}%{maven_home}
etc=%{buildroot}%{_sysconfdir}/maven
install -d "$home"/{bin,boot,lib/ext} "$etc/logging" %{buildroot}%{_bindir}
install -pm 0755 apache-maven/src/bin/{mvn,mvnDebug} "$home/bin/"
# Resolve /bin/mvn through the physical directory on merged-usr systems.
sed -i 's|cd "\$MAVEN_HOME" && pwd|cd -P "$MAVEN_HOME" \&\& pwd -P|' "$home/bin/mvn"
install -pm 0644 apache-maven/src/bin/m2.conf "$home/bin/"
install -pm 0644 apache-maven/src/conf/{settings,toolchains}.xml "$etc/"
install -pm 0644 apache-maven/src/conf/logging/simplelogger.properties "$etc/logging/"
ln -sr "$etc" "$home/conf"
for cmd in mvn mvnDebug; do
    ln -sr "$home/bin/$cmd" %{buildroot}%{_bindir}/"$cmd"
done
ln -s ../../java/plexus-classworlds/plexus-classworlds.jar "$home/boot/plexus-classworlds-system.jar"

# Only link the runtime artifacts. In particular Guice needs the classes
# classifier and the only SLF4J binding must be Maven's own provider.
for jar in %{buildroot}%{_javadir}/%{name}-lib/*.jar; do
    ln -s ../../java/%{name}-lib/"${jar##*/}" "$home/lib/"
done
for jar in aopalliance/aopalliance apache-commons-cli/commons-cli \
           apache-commons-codec/commons-codec google-guice/guice-classes \
           guava-32/{failureaccess,guava} httpcomponents-client-4/httpclient \
           httpcomponents-core-4/httpcore jakarta-annotations-api-1/jakarta.annotation-api \
           jakarta-inject-1/javax.inject jakarta-inject/jakarta.inject-api jsr305/jsr305 \
           maven-resolver/maven-resolver-{api,connector-basic,impl,named-locks,spi,util} \
           maven-resolver/maven-resolver-transport-{file,apache,wagon} \
           google-gson/gson maven-wagon/wagon-{file,http,http-shared,provider-api} \
           objectweb-asm/asm plexus-cipher/plexus-cipher \
           plexus-containers/plexus-component-annotations plexus-interpolation/plexus-interpolation \
           plexus-sec-dispatcher/plexus-sec-dispatcher plexus-utils-3/plexus-utils \
           sisu/org.eclipse.sisu.{inject,plexus} slf4j/{jcl-over-slf4j,slf4j-api}-2; do
    ln -s "../../java/$jar.jar" "$home/lib/"
done

%files
%doc README.md
%license LICENSE NOTICE
%{_bindir}/mvn
%{_bindir}/mvnDebug
%{maven_home}
%dir %{_sysconfdir}/maven
%dir %{_sysconfdir}/maven/logging
%config(noreplace) %{_sysconfdir}/maven/settings.xml
%config(noreplace) %{_sysconfdir}/maven/toolchains.xml
%config(noreplace) %{_sysconfdir}/maven/logging/simplelogger.properties

%files lib -f .mfiles-lib
%doc README.md
%license LICENSE NOTICE LICENSE.slf4j NOTICE.resolver

%changelog
%autochangelog
