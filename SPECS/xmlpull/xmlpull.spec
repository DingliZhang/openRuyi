# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           xmlpull
Version:        1.2.0
Release:        %autorelease
Summary:        XML Pull Parsing API for Java
License:        LicenseRef-openRuyi-Public-Domain
URL:            https://github.com/xmlpull-xpp3/xmlpull-xpp3
#!RemoteAsset:  sha256:8066668687f3a9160caa5b6a2bbb37a046fe7eef3054f5e79378fe25e00dcfd4
Source0:        https://codeload.github.com/xmlpull-xpp3/xmlpull-xpp3/tar.gz/refs/tags/xmlpull-xpp3-parent-%{version}#/xmlpull-xpp3-parent-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
XmlPull v1 defines a streaming interface for parsing and serializing XML.

%package xpp3-min
Summary:        XPP3 minimal implementation of the XmlPull API
License:        xpp

%description xpp3-min
The minimal MXP1 parser implements XmlPull v1 and is registered as a
service provider.

%package samples
Summary:        Java samples for the XmlPull API
License:        LicenseRef-openRuyi-Public-Domain AND xpp

%description samples
Examples of using the XmlPull APIs for stream processing, serialization
and XML-RPC decoding.

%prep
%autosetup -n xmlpull-xpp3-xmlpull-xpp3-parent-%{version}
find . -type f \( -name '*.class' -o -name '*.jar' \) -delete

%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-bundle-plugin
for module in xmlpull xpp3_min; do
    %pom_xpath_set pom:project/pom:packaging jar "$module"
    %pom_remove_plugin :maven-bundle-plugin "$module"
    %pom_add_plugin :maven-jar-plugin "$module" \
        '<configuration><archive><manifestFile>bundle.mf</manifestFile></archive></configuration>'
done

# Preserve the upstream bundle identities and exports without the Bundle Plugin.
cat > xmlpull/bundle.mf <<'MANIFEST'
Manifest-Version: 1.0
Bundle-ManifestVersion: 2
Bundle-SymbolicName: org.xmlpull.v1
Bundle-Version: %{version}
Export-Package: org.xmlpull.v1;version="%{version}"
MANIFEST

cat > xpp3_min/bundle.mf <<'MANIFEST'
Manifest-Version: 1.0
Bundle-ManifestVersion: 2
Bundle-SymbolicName: org.xmlpull.mxp1
Bundle-Version: %{version}
Export-Package: org.xmlpull.mxp1;version="%{version}"
Import-Package: org.xmlpull.v1;version="[1.2,2)"
MANIFEST

%mvn_package :xmlpull-xpp3-parent __noinstall
%mvn_package xpp3:xpp3_min xpp3-min
%mvn_package :xmlpull-samples samples
cp -p xpp3_min/LICENSE.txt LICENSE-XPP

%check
jar --describe-module --file xmlpull/target/xmlpull-%{version}.jar | \
    grep '^exports org.xmlpull.v1$'
jar --describe-module --file xpp3_min/target/xpp3_min-%{version}.jar | \
    grep '^provides org.xmlpull.v1.XmlPullParser with org.xmlpull.mxp1.MXParser$'

%files -f .mfiles
%doc xmlpull/README.adoc
%license xmlpull/LICENSE.txt

%files xpp3-min -f .mfiles-xpp3-min
%license xpp3_min/LICENSE.txt

%files samples -f .mfiles-samples
%license xmlpull/LICENSE.txt LICENSE-XPP

%changelog
%autochangelog
