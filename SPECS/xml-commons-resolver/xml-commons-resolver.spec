# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0


Name:           xml-commons-resolver
Version:        1.2
Release:        %autorelease
Summary:        Apache XML Commons catalog resolver
License:        Apache-2.0
URL:            https://xerces.apache.org/xml-commons/
#!RemoteAsset:  sha256:55dbe7bd56452c175320ce9a97b752252c5537427221323c72e9b9c1ac221efe
Source0:        https://archive.apache.org/dist/xerces/xml-commons/xml-commons-resolver-%{version}.tar.gz
#!RemoteAsset:  sha256:581d5e1783ddd7b5da1365b778dc12f79671a4309d74221c4fbd935988987a9b
Source1:        https://maven.aliyun.com/repository/central/xml-resolver/xml-resolver/%{version}/xml-resolver-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=ISO-8859-1

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit3)

%description
The resolver maps public and system identifiers and URIs to local resources
using XML catalogs. It includes adapters for SAX parsers and XSLT processors.

%prep
%autosetup
rm resolver.jar
# The release POM inherits publication metadata only from Apache 3.
cp -p %{SOURCE1} pom.xml
%pom_remove_parent
%pom_xpath_remove pom:distributionManagement/pom:status
%pom_add_dep junit:junit:4.13.2:test
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin . \
    '<configuration><systemPropertyVariables><xml.catalog.files>${project.basedir}/catalogs/catalog.xml</xml.catalog.files><xml.catalog.verbosity>1</xml.catalog.verbosity></systemPropertyVariables></configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin . \
    '<configuration><archive><manifestFile>src/manifest.resolver</manifestFile></archive></configuration>'
sed -i 's/@impl.version@/%{version}/' src/manifest.resolver
pkg=org/apache/xml/resolver
mkdir -p src/main/java src/main/resources/$pkg src/test/java/$pkg
mv src/$pkg/tests catalogs
mkdir src/test/java/$pkg/tests
mv catalogs/*.java src/test/java/$pkg/tests/
mv src/org src/main/java/
mv etc src/main/resources/$pkg/
find src/main/java -name '*.properties' -exec sh -c '
    for f do install -Dpm 0644 "$f" "src/main/resources/${f#src/main/java/}"; done
' _ {} +

%check
test -s target/surefire-reports/TEST-org.apache.xml.resolver.tests.BasicResolverTests.xml
jar tf target/xml-resolver-%{version}.jar > contents
grep -Fx org/apache/xml/resolver/tools/CatalogResolver.class contents
grep -Fx org/apache/xml/resolver/etc/catalog.dtd contents

%files -f .mfiles
%license LICENSE.resolver.txt NOTICE-resolver.txt

%changelog
%autochangelog
