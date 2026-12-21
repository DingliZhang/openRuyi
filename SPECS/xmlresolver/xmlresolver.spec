# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global data_commit 153159b505be62954d107e81f43f0fa51372d01b
%global saxon_commit 45924081b69cabf8e55baafcfb1833f7c544b823
%bcond bootstrap 1

Name:           xmlresolver
Version:        6.2.1
Release:        %autorelease
Summary:        XML catalog resolver and offline schema data
License:        Apache-2.0 AND W3C
URL:            https://xmlresolver.org/
VCS:            git:https://codeberg.org/XmlResolver/xmlresolver.git
#!RemoteAsset:  sha256:3ac2d20c084582068e71f9393140b3c29bf8bbe5f0f581bce557185fcc3c5f00
Source0:        https://codeberg.org/api/v1/repos/XmlResolver/xmlresolver/archive/1fb63e8a597d3292ce8ffe9e7f814b9883c191ac.tar.gz#/%{name}-%{version}.tar.gz
# Match the data submodule pinned in this release.
#!RemoteAsset:  sha256:339762ae0ca1ca61bae05e80c28ecbc9ea7bc8a750c5e7d544d3cb5626d1dc7c
Source1:        https://codeberg.org/api/v1/repos/XmlResolver/xmlresolverdata/archive/%{data_commit}.tar.gz#/xmlresolverdata-%{data_commit}.tar.gz
#!RemoteAsset:  sha256:b83cb37d9d32f1e2e705fa58716b921b1fff037c70bd78e207882a05dd5133c6
Source2:        https://maven.aliyun.com/repository/central/org/xmlresolver/xmlresolver/%{version}/xmlresolver-%{version}.pom
# Jing needs Saxon to build and Saxon now needs this resolver.
# Use only source files for the bootstrap compiler path and catalog generator.
#!RemoteAsset:  sha256:d2c2e2f481ed36fc65d10969c53ba8535d51b7617b505dffcab1293e38b867e9
Source3:        https://codeload.github.com/relaxng/jing-trang/tar.gz/refs/tags/V20241231#/jing-trang-V20241231.tar.gz
#!RemoteAsset:  sha256:2c9ff507ec9ec8b7864d3e0cdb6d60eb5d48bd7aa772153b0594063b744bc00d
Source4:        https://raw.githubusercontent.com/Saxonica/Saxon-HE/%{saxon_commit}/13/source/saxon13-1source.zip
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
%autosetup -n %{name} -a 1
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
%mvn_artifact %{SOURCE2} xmlresolver.jar
%mvn_artifact org.xmlresolver:xmlresolver:jar:data:%{version} xmlresolver-data.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.md xmlresolverdata/src/notices/w3c-license.txt

%changelog
%autochangelog
