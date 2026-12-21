# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven RPM builds use XMvn, so XMvn starts with the JPB toolchain.
%bcond bootstrap 1
%global maven_version 3.10.3
%global xmvn_home %{_datadir}/xmvn

Name:           xmvn
Version:        4.3.0
Release:        %autorelease
Summary:        Offline Maven extensions for RPM builds
License:        Apache-2.0
URL:            https://fedora-java.github.io/xmvn/
VCS:            git:https://github.com/fedora-java/xmvn.git
#!RemoteAsset:  sha256:a0aed0f5bcdba5d03f086f8aaeef269a74832bd646d361068c09d1bc25c6da83
Source0:        https://github.com/fedora-java/xmvn/releases/download/%{version}/xmvn-%{version}.tar.xz
# Use the upstream launcher and settings templates for the standalone XMvn home.
#!RemoteAsset:  sha256:cf71a9ef4510d09054a8e1d7f44f5d3ba75afc333554c09483882e11817cf895
Source1:        https://archive.apache.org/dist/maven/maven-3/%{maven_version}/source/apache-maven-%{maven_version}-src.tar.gz
BuildArch:      noarch

# Resolve extension lifecycles in each Maven project realm.
Patch0:         2000-Look-up-lifecycles-in-the-project-realm.patch
# Maven Resolver 2 can deliver workspace results from parallel collector threads.
Patch1:         2001-synchronize-workspace-resolutions.patch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.beust:jcommander)
BuildRequires:  mvn(javax.inject:javax.inject)
BuildRequires:  mvn(org.apache.commons:commons-compress)
BuildRequires:  mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:  mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:  mvn(org.apache.maven:maven-artifact)
BuildRequires:  mvn(org.apache.maven:maven-core)
BuildRequires:  mvn(org.apache.maven:maven-model)
BuildRequires:  mvn(org.apache.maven:maven-model-builder)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)
BuildRequires:  mvn(org.codehaus.modello:modello-maven-plugin)
BuildRequires:  mvn(org.easymock:easymock)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.inject)
BuildRequires:  mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires:  mvn(org.eclipse.sisu:sisu-maven-plugin)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.slf4j:slf4j-simple)
BuildRequires:  mvn(org.xmlunit:xmlunit-assertj3)
%endif

# The launcher uses the Maven core and its transport implementations.
Requires:       java-devel
Requires:       javapackages-tools
Requires:       maven-lib
Requires:       maven-resolver
Requires:       maven-wagon
Requires:       mvn(com.beust:jcommander)
Requires:       mvn(jakarta.inject:jakarta.inject-api)
Requires:       mvn(org.slf4j:jcl-over-slf4j:2)
Requires:       mvn(commons-io:commons-io)
Requires:       mvn(org.apache.commons:commons-compress)
Requires:       mvn(org.apache.commons:commons-lang3)
Requires:       mvn(org.slf4j:slf4j-simple)

%description
XMvn builds Maven projects using artifacts installed by RPM packages. It
also provides commands to install, resolve, and substitute Maven artifacts.

%prep
%autosetup -n xmvn-%{version} -p1

# The RPM assembles its Maven home from system RPMs.
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_remove_plugin :maven-jar-plugin xmvn-tools

%build
# The XMvn connector in JPB runs verify. Register the reactor artifacts
# explicitly so that the install goal does not load both connector versions.
%{?jpb_env} xmvn -B -o -Dmaven.test.skip=true -P\!quality verify

%mvn_artifact pom.xml
%mvn_artifact xmvn-parent/pom.xml
%mvn_artifact xmvn-tools/pom.xml
for module in xmvn-api xmvn-connector xmvn-core xmvn-mojo; do
    %mvn_artifact "$module/pom.xml" "$module/target/$module-%{version}.jar"
done
for module in xmvn-install xmvn-resolve xmvn-subst; do
    %mvn_artifact "xmvn-tools/$module/pom.xml" "xmvn-tools/$module/target/$module-%{version}.jar"
done

%install
%mvn_install
maven_templates="apache-maven-%{maven_version}/apache-maven/src"
tar -xf %{SOURCE1} "$maven_templates/bin/mvn" "$maven_templates/conf/settings.xml" \
    "$maven_templates/conf/logging/simplelogger.properties"

install -Dpm 0755 "$maven_templates/bin/mvn" %{buildroot}%{xmvn_home}/bin/mvn
# Use physical paths so the launcher works through /bin on merged-usr.
sed -i 's|cd "\$MAVEN_HOME" && pwd|cd -P "$MAVEN_HOME" \&\& pwd -P|' \
    %{buildroot}%{xmvn_home}/bin/mvn
install -Dpm 0644 "$maven_templates/conf/settings.xml" \
    %{buildroot}%{xmvn_home}/conf/settings.xml
install -Dpm 0644 "$maven_templates/conf/logging/simplelogger.properties" \
    %{buildroot}%{xmvn_home}/conf/logging/simplelogger.properties
sed -i 's|<offline>false</offline>|<offline>true</offline>|' \
    %{buildroot}%{xmvn_home}/conf/settings.xml

install -d %{buildroot}%{_bindir} %{buildroot}%{xmvn_home}/boot
ln -s ../share/xmvn/bin/mvn %{buildroot}%{_bindir}/xmvn
ln -s ../../java/plexus-classworlds/plexus-classworlds.jar \
    %{buildroot}%{xmvn_home}/boot/plexus-classworlds-system.jar

# Both Maven core and the XMvn connector use jars owned by system RPMs.
cat > %{buildroot}%{xmvn_home}/bin/m2.conf <<'CLASSWORLDS'
main is org.apache.maven.cli.MavenCli from plexus.core

[plexus.core]
load ${maven.home}/conf/logging
load %{_javadir}/xmvn/xmvn-api.jar
load %{_javadir}/xmvn/xmvn-core.jar
load %{_javadir}/xmvn/xmvn-connector.jar
load %{_javadir}/maven-lib/*.jar
load %{_javadir}/maven-resolver/*.jar
load %{_javadir}/maven-wagon/*.jar
load %{_javadir}/aopalliance/aopalliance.jar
load %{_javadir}/apache-commons-cli/commons-cli.jar
load %{_javadir}/apache-commons-codec/commons-codec.jar
load %{_javadir}/apache-commons-io/commons-io.jar
load %{_javadir}/google-guice/guice-classes.jar
load %{_javadir}/guava-32/*.jar
load %{_javadir}/httpcomponents-client-4/*.jar
load %{_javadir}/httpcomponents-core-4/*.jar
load %{_javadir}/jakarta-annotations-api-1/*.jar
load %{_javadir}/jakarta-inject-1/*.jar
load %{_javadir}/jakarta-inject/*.jar
load %{_javadir}/google-gson/gson.jar
load %{_javadir}/objectweb-asm/*.jar
load %{_javadir}/plexus-cipher/plexus-cipher.jar
load %{_javadir}/plexus-containers/plexus-component-annotations.jar
load %{_javadir}/plexus-interpolation/plexus-interpolation.jar
load %{_javadir}/plexus-sec-dispatcher/plexus-sec-dispatcher.jar
load %{_javadir}/plexus-utils-3/plexus-utils.jar
load %{_javadir}/sisu/*.jar
load %{_javadir}/slf4j/slf4j-api-2.jar
load %{_javadir}/slf4j/jcl-over-slf4j-2.jar
CLASSWORLDS

%jpackage_script org.fedoraproject.xmvn.tools.install.cli.InstallerCli "" "" xmvn/xmvn-install:xmvn/xmvn-api:xmvn/xmvn-core:beust-jcommander/jcommander:slf4j-1/slf4j-api:slf4j-1/slf4j-simple:objectweb-asm/asm:apache-commons-compress/commons-compress:apache-commons-lang/commons-lang3:apache-commons-io/commons-io xmvn-install
%jpackage_script org.fedoraproject.xmvn.tools.resolve.ResolverCli "" "" xmvn/xmvn-resolve:xmvn/xmvn-api:xmvn/xmvn-core:beust-jcommander/jcommander xmvn-resolve
%jpackage_script org.fedoraproject.xmvn.tools.subst.SubstCli "" "" xmvn/xmvn-subst:xmvn/xmvn-api:xmvn/xmvn-core:beust-jcommander/jcommander xmvn-subst

%files -f .mfiles
%doc AUTHORS README.md
%license LICENSE NOTICE
%{_bindir}/xmvn
%{_bindir}/xmvn-install
%{_bindir}/xmvn-resolve
%{_bindir}/xmvn-subst
%{xmvn_home}/

%changelog
%autochangelog
