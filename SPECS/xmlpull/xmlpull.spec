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

# Register the XML serializer as a service provider.
Patch2000:      2000-enable-xml-serializer-service.patch

BuildOption(build):  -j

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)

%description
XmlPull v1 defines a streaming interface for parsing and serializing XML.

%package xpp3-min
Summary:        XPP3 streaming parser and serializer for XmlPull
License:        xpp

%description xpp3-min
MXParser and MXSerializer provide the XmlPull v1 services for reading and
writing XML streams.

%package samples
Summary:        Java samples for the XmlPull API
License:        LicenseRef-openRuyi-Public-Domain AND xpp

%description samples
Examples of using the XmlPull APIs for stream processing, serialization
and XML-RPC decoding.

%prep
%autosetup -p1 -n xmlpull-xpp3-xmlpull-xpp3-parent-%{version}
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

# The upstream Maven module builds only MXParser. Register the matching
# MXSerializer on both the class path and the module path.
xpp=xpp3_unmavenized/src/java
cp -a "$xpp"/serializer_impl/org xpp3_min/src/main/java/
printf '%s\n' org.xmlpull.mxp1_serializer.MXSerializer > \
    xpp3_min/src/main/resources/META-INF/services/org.xmlpull.v1.XmlSerializer

# Exercise both services using the upstream builder tests.
mkdir -p xpp3_min/src/test/java
cp -a "$xpp"/{builder,builder_tests}/org xpp3_min/src/test/java/
# Run each test class once. PackageTests repeats a subset and
# BuilderUtilTestCase only provides helpers.
%pom_add_plugin :maven-surefire-plugin xpp3_min '
    <configuration>
      <includes><include>**/Test*.java</include></includes>
    </configuration>'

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
Export-Package: org.xmlpull.mxp1;version="%{version}",
 org.xmlpull.mxp1_serializer;version="%{version}"
Import-Package: org.xmlpull.v1;version="[1.2,2)"
MANIFEST

%mvn_package :xmlpull-xpp3-parent __noinstall
%mvn_package xpp3:xpp3_min xpp3-min
%mvn_package :xmlpull-samples samples
cp -p xpp3_min/LICENSE.txt LICENSE-XPP

%files -f .mfiles
%doc xmlpull/README.adoc
%license xmlpull/LICENSE.txt

%files xpp3-min -f .mfiles-xpp3-min
%license xpp3_min/LICENSE.txt

%files samples -f .mfiles-samples
%license xmlpull/LICENSE.txt LICENSE-XPP

%changelog
%autochangelog
