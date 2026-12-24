# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1
%bcond tests 1

Name:           apache-commons-compress
Version:        1.28.0
Release:        %autorelease
Summary:        Archive and compression APIs for Java
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-compress/
VCS:            git:https://github.com/apache/commons-compress.git
#!RemoteAsset:  sha256:5c870fa454221b24c81d10a28031a9183d55f2baab92c160ecc985e51a387662
Source0:        https://archive.apache.org/dist/commons/compress/source/commons-compress-%{version}-src.tar.gz
BuildArch:      noarch

# The repository has no Java decoder for org.brotli:dec.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/commons-compress/0001-Remove-Brotli-compressor.patch
Patch0:         2000-remove-brotli-compressor.patch
%if %{with bootstrap}
# zstd-jni needs the Maven toolchain being bootstrapped.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/commons-compress/0002-Remove-ZSTD-compressor.patch
Patch1:         2001-remove-zstd-compressor.patch
%endif

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(com.github.luben:zstd-jni)
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-source-plugin)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.tukaani:xz)
%if %{with tests}
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires:  mvn(org.mockito:mockito-core)
%endif

# Both builds provide the same Maven coordinate. Only this build has the Zstd classes.
Provides:       %{name}(zstd)
%endif

%description
Archive and compression APIs for Java.

%prep
%autosetup -n commons-compress-%{version}-src -p1

%if %{with bootstrap}
%pom_remove_dep com.github.luben:zstd-jni
rm -r src/{main,test}/java/org/apache/commons/compress/compressors/zstandard
%else
# The packaged parent lacks the ASM and Mockito version properties.
%pom_change_dep org.ow2.asm:asm org.ow2.asm:asm:any
%pom_change_dep org.mockito:mockito-core org.mockito:mockito-core:any

# Omit site descriptors and release reports inherited from commons-parent.
%pom_add_plugin :maven-site-plugin . '
  <executions><execution><id>attach-descriptor</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.apache.rat:apache-rat-plugin . '
  <executions><execution><id>rat-check</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.cyclonedx:cyclonedx-maven-plugin . '
  <executions><execution><id>build-sbom-cyclonedx</id><phase>none</phase></execution></executions>'
%pom_add_plugin org.spdx:spdx-maven-plugin . '
  <executions><execution><id>build-sbom-spdx</id><phase>none</phase></execution></executions>'

# The module-name profile supplies the automatic module name.
%pom_add_plugin org.moditect:moditect-maven-plugin . '
  <executions><execution><id>add-module-infos</id><phase>none</phase></execution></executions>'
%endif

%pom_remove_dep io.airlift:aircompressor
%pom_remove_dep org.brotli:dec
rm -r src/{main,test}/java/org/apache/commons/compress/compressors/brotli
%pom_remove_plugin -r :maven-javadoc-plugin
# These optional test frameworks are unavailable in the offline build.
%pom_remove_dep org.mockito:mockito-junit-jupiter
%pom_remove_dep com.github.marschall:memoryfilesystem
%pom_remove_dep org.ops4j.pax.exam:
%pom_remove_dep org.apache.felix:org.apache.felix.framework
%pom_remove_dep org.junit-pioneer:junit-pioneer
%pom_add_dep junit:junit:4.13.2:test
find src/test/java -type f -name '*.java' \
    -exec sed -i 's/shaded\.org\.apache\.commons\./org.apache.commons./g' {} +
%if %{with bootstrap}
find src/test/java -type f -name '*.java' \
    -exec grep -Eq 'org\.apache\.commons\.compress\.compressors\.zstandard|com\.github\.luben' {} \; -delete
%endif
find src/test/java -type f -name '*.java' \
    -exec grep -Eq 'org\.mockito\.junit\.jupiter|com\.github\.marschall|org\.ops4j\.pax\.exam|org\.junitpioneer|io\.airlift|org\.brotli' {} \; -delete

%build
# Exercise both streaming adapters with the same locally generated ZIP fixture.
jar --create --file src/test/resources/changes.zip --no-compress --no-manifest \
    -C src/test/resources test1.xml -C src/test/resources test2.xml
sed -i '/void testDeleteFromZip(/,/^    }/ s/getFile("bla.zip")/getFile("changes.zip")/' \
    src/test/java/org/apache/commons/compress/changes/{ChangeSetRawTypesTest,ChangeSetSafeTypesTest}.java

%if %{with bootstrap}
%mvn_build -j
%else
# Use the reactor classes before the copy of Commons Compress in Surefire's
# plugin dependencies. The latter can be the bootstrap build without Zstd.
%mvn_build -j -- -Pmodule-name,!jacoco,!japicmp -Dmaven.compiler.release=8 \
    -DbuildNumber.skip=true -Dsurefire.useSystemClassLoader=false
%endif

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
