# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global data_commit 57570551b74a2a6e56e9bd8b445023aeece95470
%global saxon_commit 45924081b69cabf8e55baafcfb1833f7c544b823
%bcond bootstrap 1

Name:           xmlresolver
Version:        6.2.1
Release:        %autorelease
Summary:        XML catalog resolver and offline schema data
License:        Apache-2.0 AND W3C
URL:            https://xmlresolver.org/
VCS:            git:https://codeberg.org/XmlResolver/xmlresolver.git
# The GitHub mirror ends at 6.0.21. Apply the four subsequent upstream
# commits affecting the library to reproduce the 6.2.1 sources at
# https://codeberg.org/XmlResolver/xmlresolver/src/commit/1fb63e8a597d3292ce8ffe9e7f814b9883c191ac
#!RemoteAsset:  sha256:7241fecf24de54f028c408fac5cce9c9551eb0c878f65c1137011a0f01dcb49d
Source0:        https://codeload.github.com/xmlresolver/xmlresolver/tar.gz/refs/tags/6.0.21#/xmlresolver-6.0.21.tar.gz
# The data and transformation files match the 6.2.1 submodule at
# https://codeberg.org/XmlResolver/xmlresolverdata/src/commit/153159b505be62954d107e81f43f0fa51372d01b
#!RemoteAsset:  sha256:1df4f3f9b3a779c903776d6897380e9e273825cc88105ff63dca84ee24e6d035
Source1:        https://codeload.github.com/xmlresolver/xmlresolverdata/tar.gz/%{data_commit}#/xmlresolverdata-%{data_commit}.tar.gz
#!RemoteAsset:  sha256:b83cb37d9d32f1e2e705fa58716b921b1fff037c70bd78e207882a05dd5133c6
Source2:        https://maven.aliyun.com/repository/central/org/xmlresolver/xmlresolver/%{version}/xmlresolver-%{version}.pom
# Jing needs Saxon to build and Saxon now needs this resolver.
# Use only source files for the bootstrap compiler path and catalog generator.
#!RemoteAsset:  sha256:d2c2e2f481ed36fc65d10969c53ba8535d51b7617b505dffcab1293e38b867e9
Source3:        https://codeload.github.com/relaxng/jing-trang/tar.gz/refs/tags/V20241231#/jing-trang-V20241231.tar.gz
#!RemoteAsset:  sha256:2c9ff507ec9ec8b7864d3e0cdb6d60eb5d48bd7aa772153b0594063b744bc00d
Source4:        https://raw.githubusercontent.com/Saxonica/Saxon-HE/%{saxon_commit}/13/source/saxon13-1source.zip
# https://codeberg.org/XmlResolver/xmlresolver/commit/88ef4313a278f9772297de48b11485c02e95fcc8
Patch0:         0001-support-http-redirects.patch
# https://codeberg.org/XmlResolver/xmlresolver/commit/7a7f3f69c2e1c9fed9b0dabc756d9e9ddf677cc3
Patch1:         0002-update-catalog-handling.patch
# https://codeberg.org/XmlResolver/xmlresolver/commit/d715f479d65e67b8d27ebc00e27a96fc039c8797
Patch2:         0003-escape-utf8.patch
# https://codeberg.org/XmlResolver/xmlresolver/commit/199f3bc80054635f1867cbbe5c6894c397d9e392
Patch3:         0004-filter-allowed-resources.patch
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(xerces:xercesImpl)
%if %{with bootstrap}
BuildRequires:  unzip
BuildRequires:  mvn(isorelax:isorelax)
BuildRequires:  mvn(jline:jline)
%else
BuildRequires:  mvn(net.sf.saxon:Saxon-HE)
BuildRequires:  mvn(org.relaxng:jing)
%endif

%description
XML Resolver resolves external entities and URIs using OASIS XML catalogs.
The data artifact supplies catalogs and local copies of common schemas.

%prep
%autosetup -n %{name}-6.0.21 -p1 -a 1
mv xmlresolverdata-%{data_commit} xmlresolverdata
%if %{with bootstrap}
tar -xf %{SOURCE3}
unzip -q %{SOURCE4} -d saxon
%endif
cat > BuildConfig.java <<'EOF'
package org.xmlresolver;
public final class BuildConfig {
    public static final String appName = "org.xmlresolver";
    public static final String VERSION = "%{version}";
}
EOF

%build
mkdir -p classes data-jar/org/xmlresolver
find src/main/java -name '*.java' | LC_ALL=C sort > sources
%if %{with bootstrap}
# Resolve the optional validation API without packaging any Jing classes.
jing_sources=$(printf '%%s:' jing-trang-*/mod/*/src/main)
cp=$(xmvn-resolve -c xerces:xercesImpl isorelax:isorelax)
%else
jing_sources=
cp=$(xmvn-resolve -c xerces:xercesImpl org.relaxng:jing)
%endif
javac --release 8 -implicit:none -encoding UTF-8 -d classes -cp "$cp" \
    -sourcepath "${jing_sources%%:}" BuildConfig.java @sources
cp -a src/main/resources/. classes/
echo 'Automatic-Module-Name: org.xmlresolver.xmlresolver' > resolver.mf
jar --create --file xmlresolver.jar --manifest resolver.mf -C classes .

%if %{with bootstrap}
# Keep the XSLT processor on the tool path only.
cp="xmlresolver.jar:$(xmvn-resolve jline:jline)"
javac -J-Xmx2g --release 17 -encoding UTF-8 -d bootstrap -cp "$cp" \
    -sourcepath saxon saxon/net/sf/saxon/Transform.java
cp="$cp:bootstrap:saxon"
%else
cp="xmlresolver.jar:$(xmvn-resolve net.sf.saxon:Saxon-HE)"
%endif
data=data-jar/org/xmlresolver
cp -a xmlresolverdata/src/data/. "$data/"
rm "$data/manifest.xml"
cp -a xmlresolverdata/src/notices "$data/"
java -cp "$cp" net.sf.saxon.Transform -s:xmlresolverdata/src/data/manifest.xml \
    -xsl:xmlresolverdata/tools/make-catalog.xsl -o:"$data/catalog.xml"
echo 'Automatic-Module-Name: org.xmlresolver.xmlresolver_data' > data.mf
jar --create --file xmlresolver-data.jar --manifest data.mf -C data-jar .
# XMvn skips classified JARs unless they are explicitly assigned to a package.
%mvn_package :xmlresolver:jar:data: __default
%mvn_artifact %{SOURCE2} xmlresolver.jar
%mvn_artifact org.xmlresolver:xmlresolver:jar:data:%{version} xmlresolver-data.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.md xmlresolverdata/src/notices/w3c-license.txt

%changelog
%autochangelog
