# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           felix-framework
Version:        8.1.0
Release:        %autorelease
Summary:        Apache Felix OSGi framework
License:        Apache-2.0
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:26c1c6f93a8600b8a0aa136eae9f9246dffdca3376458a400dfe006aa91c5498
Source0:        https://archive.apache.org/dist/felix/org.apache.felix.framework-%{version}-source-release.tar.gz
#!RemoteAsset:  sha256:9cf339115237be9ef95cd81d0cb5367d29938628f800ef05a4105e15ea05fcb0
Source1:        https://archive.apache.org/dist/felix/org.apache.felix.main-%{version}-source-release.tar.gz
BuildArch:      noarch
BuildSystem:    maven
# The launcher includes the Java 11 framework classes.
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dfelix.java.version=11
BuildOption(build):  -DargLine=-XX:ActiveProcessorCount=4

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.resolver)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.platform:junit-platform-launcher)
BuildRequires:  mvn(org.mockito:mockito-core)
BuildRequires:  mvn(org.osgi:osgi.annotation)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-tree)

%description
Apache Felix implements the OSGi R8 framework for loading and managing
Java bundles.

%package -n felix-main
Summary:        Standalone launcher for the Apache Felix OSGi framework

%description -n felix-main
The Apache Felix launcher embeds the framework and can install and start
bundles from a configured directory.

%prep
%autosetup -c -a1
mv org.apache.felix.framework-%{version} framework
mv org.apache.felix.main-%{version} main
cat > pom.xml <<'POM'
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.felix</groupId>
  <artifactId>felix-framework-reactor</artifactId>
  <version>%{version}</version>
  <packaging>pom</packaging>
  <modules>
    <module>framework</module>
    <module>main</module>
  </modules>
</project>
POM

# Compile the upstream JPMS descriptors with the JDK tools.
for module in framework main; do
    sed -n '/<moduleInfoSource>/,/<\/moduleInfoSource>/{ /moduleInfoSource/!p; }' \
        "$module/pom.xml" > "$module/module-info.java"
    %pom_remove_plugin :moditect-maven-plugin "$module"
    %pom_remove_plugin :maven-source-plugin "$module"
done

%pom_change_dep org.osgi:org.osgi.annotation org.osgi:osgi.annotation framework
%pom_remove_plugin :apache-rat-plugin framework
# Copying extra shell bundles and building the binary distribution are
# separate from the Maven launcher artifact.
%pom_remove_plugin :maven-dependency-plugin main
%pom_xpath_remove 'pom:plugin[pom:artifactId="maven-antrun-plugin" and pom:executions/pom:execution/pom:id="copy"]' main

%mvn_package :felix-framework-reactor __noinstall
%mvn_package :org.apache.felix.main main

%build -a
for module in framework main; do
    artifact="$module/target/org.apache.felix.$module-%{version}.jar"
    javac --release 11 --module-version %{version} --patch-module org.apache.felix.$module="$artifact" \
        -d "$module/target/jpms" "$module/module-info.java"
    if [ "$module" = main ]; then
        jar --update --file "$artifact" --main-class org.apache.felix.main.Main \
            -C "$module/target/jpms" module-info.class
    else
        jar --update --file "$artifact" -C "$module/target/jpms" module-info.class
    fi
done

%files -f .mfiles
%doc framework/README.md
%license framework/LICENSE framework/NOTICE

%files -n felix-main -f .mfiles-main
%license main/LICENSE main/NOTICE

%changelog
%autochangelog
