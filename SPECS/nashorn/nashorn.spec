# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nashorn
Version:        15.7
Release:        %autorelease
Summary:        OpenJDK JavaScript engine for the Java scripting API
License:        GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://github.com/openjdk/nashorn
VCS:            git:https://github.com/openjdk/nashorn.git
#!RemoteAsset:  sha256:55c03189f9ab82fdc200dc66691df06309d0c9f2e1b066a187dc6aea6224e093
Source0:        https://codeload.github.com/openjdk/nashorn/tar.gz/refs/tags/release-%{version}#/%{name}-release-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  ant
BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-analysis)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.ow2.asm:asm-util)

%description
Nashorn implements ECMAScript on the JVM. It registers the JavaScript
engine with JSR 223 and provides Java interoperability using Dynalink.

%prep
%autosetup -n %{name}-release-%{version}
# Ant compiles the Java module and runs the upstream nasgen transformer.
# Use system ASM modules for the bytecode generation step.
sed -i -e '/<antcall target="get-testng"/d' \
       -e 's/ index="true"//' \
       -e '/<get dest="${deps.dir}"/,/<\/get>/d' make/nashorn/build.xml
mkdir -p build/nashorn/dependencies
ln -s %{_javadir}/objectweb-asm/asm{,-analysis,-commons,-tree,-util}.jar build/nashorn/dependencies/
sed -e 's/NASHORN_VERSION/%{version}/g' -e 's/ASM_VERSION/any/g' make/nashorn/nashorn-core.pom > pom.xml

# Preserve the version section produced by the upstream Ant jar task.
# Its JAR index would point to nashorn.jar instead of nashorn-core.jar.
%pom_add_plugin :maven-jar-plugin . '
  <configuration>
    <archive>
      <manifestFile>target/classes/META-INF/MANIFEST.MF</manifestFile>
    </archive>
  </configuration>'

%build -p
ant -f make/nashorn/build.xml jar
mkdir -p target/classes
(cd target/classes && jar xf ../../build/nashorn/dist/nashorn.jar)

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE ADDITIONAL_LICENSE_INFO ASSEMBLY_EXCEPTION

%changelog
%autochangelog
