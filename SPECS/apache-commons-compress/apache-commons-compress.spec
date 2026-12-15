# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Maven and XMvn need this library in the ordinary build environment.
%bcond bootstrap 1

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
# JPB downstream patch for the offline toolchain.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/commons-compress/0001-Remove-Brotli-compressor.patch
Patch0:         2000-remove-brotli-compressor.patch
# JPB downstream patch for the offline toolchain.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/commons-compress/0002-Remove-ZSTD-compressor.patch
Patch1:         2001-remove-zstd-compressor.patch
# JPB downstream patch for the offline toolchain.
# https://github.com/fedora-java/javapackages-bootstrap/blob/1.28.0/patches/commons-compress/0003-Remove-Pack200-compressor.patch
Patch2:         2002-remove-pack200-compressor.patch

%if %{with bootstrap}
BuildRequires:  javapackages-bootstrap
%else
BuildRequires:  maven-local
BuildRequires:  mvn(commons-codec:commons-codec)
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-parent:pom:)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.tukaani:xz)
%endif

%description
Archive and compression APIs for Java.

%prep
%autosetup -n commons-compress-%{version}-src -p1

%pom_remove_dep io.airlift:aircompressor
%pom_remove_dep com.github.luben:zstd-jni
%pom_remove_dep org.brotli:dec
rm -r src/main/java/org/apache/commons/compress/compressors/{brotli,zstandard}
rm -r src/test/java/org/apache/commons/compress/compressors/{brotli,zstandard}
%pom_remove_plugin -r :maven-javadoc-plugin
# The bootstrap repository omits the test-only OSGi and filesystem frameworks.
%pom_remove_dep org.mockito:mockito-junit-jupiter
%pom_remove_dep com.github.marschall:memoryfilesystem
%pom_remove_dep org.ops4j.pax.exam:
%pom_remove_dep org.apache.felix:org.apache.felix.framework
%pom_remove_dep org.junit-pioneer:junit-pioneer
%pom_add_dep junit:junit:4.13.2:test
find src/test/java -type f -name '*.java' \
    -exec sed -i 's/shaded\.org\.apache\.commons\./org.apache.commons./g' {} +
find src/test/java -type f -name '*.java' \
    -exec grep -Eq 'org\.mockito\.junit\.jupiter|com\.github\.marschall|org\.ops4j\.pax\.exam|org\.junitpioneer|org\.apache\.commons\.compress\.compressors\.zstandard|com\.github\.luben|io\.airlift|org\.brotli' {} \; -delete

%build
# Exercise both streaming adapters with the same locally generated ZIP fixture.
jar --create --file src/test/resources/changes.zip --no-compress --no-manifest \
    -C src/test/resources test1.xml -C src/test/resources test2.xml
sed -i '/void testDeleteFromZip(/,/^    }/ s/getFile("bla.zip")/getFile("changes.zip")/' \
    src/test/java/org/apache/commons/compress/changes/{ChangeSetRawTypesTest,ChangeSetSafeTypesTest}.java
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
