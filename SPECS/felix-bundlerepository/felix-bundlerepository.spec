# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global artifact org.apache.felix.bundlerepository

%bcond_without tests

Name:           felix-bundlerepository
Version:        1.6.6
Release:        %autorelease
Summary:        Apache Felix OSGi Bundle Repository service
License:        Apache-2.0 AND MIT AND LicenseRef-openRuyi-Public-Domain
URL:            https://felix.apache.org/
VCS:            git:https://github.com/apache/felix-dev.git
#!RemoteAsset:  sha256:cdf1a16e2cd1779f403d58225666c6eee6e4018e9775d195f227b77ae9a88da4
Source0:        https://archive.apache.org/dist/felix/%{artifact}-%{version}-source-release.tar.gz
Source1:        bundle.bnd
Source2:        BuildObrBundle.java
BuildArch:      noarch
BuildSystem:    maven

BuildOption(build):  -j -- -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires:  mvn(biz.aQute.bnd:biz.aQute.bnd.util)
BuildRequires:  mvn(net.sf.kxml:kxml2)
BuildRequires:  mvn(org.apache.felix:felix-parent:pom:7)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.shell)
BuildRequires:  mvn(org.apache.felix:org.apache.felix.utils)
BuildRequires:  mvn(org.apache.felix:org.osgi.service.obr)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.dto)
BuildRequires:  mvn(org.osgi:org.osgi.framework)
BuildRequires:  mvn(org.osgi:org.osgi.resource)
BuildRequires:  mvn(org.osgi:org.osgi.service.cm)
BuildRequires:  mvn(org.osgi:org.osgi.service.log)
BuildRequires:  mvn(org.osgi:org.osgi.service.repository)
BuildRequires:  mvn(org.osgi:org.osgi.util.function)
BuildRequires:  mvn(org.osgi:org.osgi.util.promise)
BuildRequires:  mvn(org.osgi:org.osgi.util.tracker)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(xmlpull:xmlpull)
BuildRequires:  unzip
%if %{with tests}
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.easymock:easymock)
%endif

%description
Apache Felix Bundle Repository reads and writes OSGi repository indexes,
resolves bundle requirements and provides repository commands and URL
handling in the OSGi framework.

%prep
%autosetup -n %{artifact}-%{version}
%pom_xpath_set pom:project/pom:parent/pom:version 7
%pom_xpath_set pom:project/pom:parent/pom:relativePath ''
%pom_xpath_set pom:project/pom:packaging jar
%pom_remove_plugin :maven-bundle-plugin
%pom_remove_plugin :apache-rat-plugin
%pom_change_dep :org.apache.felix.utils org.apache.felix:org.apache.felix.utils:1.6.0
%pom_change_dep org.osgi:org.osgi.core org.osgi:org.osgi.core:6.0.0
%pom_remove_dep org.osgi:org.osgi.compendium
%pom_add_dep org.osgi:org.osgi.service.log:1.3.0
%pom_add_dep xmlpull:xmlpull:1.2.0
%pom_xpath_inject "pom:project/pom:dependencies/pom:dependency[pom:artifactId='xmlpull']" '<optional>true</optional>'
cp -p %{_licensedir}/xmlpull/LICENSE.txt LICENSE.xmlpull

# OSGi Core 6 declares Version.compareTo with a typed parameter.
sed -i 's/bestVersion.compareTo(v)/bestVersion.compareTo((Version) v)/g' \
    src/main/java/org/apache/felix/bundlerepository/impl/ResolverImpl.java

# StAX selects an XMLInputFactory through the standard provider mechanism.
# The JDK supplies the default implementation used by the offline tests.
%pom_remove_dep org.codehaus.woodstox:woodstox-core-asl

%if %{with tests}
%pom_change_dep org.easymock:easymock org.easymock:easymock:5.7.0:test
# The test filter accepts all inputs. OSGi Core 6 also takes a Map.
sed -i '/public boolean matchCase(Dictionary dictionary)/i\
            public boolean matches(java.util.Map<String, ?> properties) {\
                return true;\
            }' \
    src/test/java/org/apache/felix/bundlerepository/impl/RepositoryImplTest.java
%pom_add_dep junit:junit:4.13.2:test
for source in RepositoryAdminTest ResolverImplTest StaxParserTest; do
    sed -i \
        -e '/^import org.easymock.internal.matchers.Captures;/d' \
        -e 's/final Capture c = new Capture();/final Capture<String> c = Capture.newInstance();/' \
        -e 's/(String) capture(c)/EasyMock.capture(c)/' \
        -e '/^    static Object capture(Capture capture) {$/,/^    }$/d' \
        "src/test/java/org/apache/felix/bundlerepository/impl/$source.java"
done
%else
%pom_remove_dep org.easymock:easymock
%endif

%build -a
# Use Bndlib directly since the Maven Bundle Plugin depends on OBR.
archive=target/%{artifact}-%{version}.jar
unzip -q "$archive" 'META-INF/maven/*' -d target/bundle-resources
bnd_classpath=$(xmvn-resolve \
    biz.aQute.bnd:biz.aQute.bndlib \
    biz.aQute.bnd:biz.aQute.bnd.util \
    org.osgi:org.osgi.dto \
    org.osgi:org.osgi.framework \
    org.osgi:org.osgi.resource \
    org.osgi:org.osgi.service.log \
    org.osgi:org.osgi.service.repository \
    org.osgi:org.osgi.util.function \
    org.osgi:org.osgi.util.promise \
    org.osgi:org.osgi.util.tracker \
    org.slf4j:slf4j-api | paste -sd:)
java -cp "$bnd_classpath" %{SOURCE2} %{SOURCE1} "$archive" %{version} \
    target/classes \
    "$(xmvn-resolve org.apache.felix:org.apache.felix.utils)" \
    "$(xmvn-resolve org.apache.felix:org.apache.felix.shell)" \
    "$(xmvn-resolve org.apache.felix:org.osgi.service.obr)" \
    "$(xmvn-resolve net.sf.kxml:kxml2)" \
    "$(xmvn-resolve xmlpull:xmlpull)" \
    "$(xmvn-resolve org.osgi:org.osgi.core)" \
    "$(xmvn-resolve org.osgi:org.osgi.service.cm)" \
    "$(xmvn-resolve org.osgi:org.osgi.service.log)"

%check
archive=target/%{artifact}-%{version}.jar
jar tf "$archive" > target/jar-contents
for entry in \
    org/apache/felix/bundlerepository/impl/Activator.class \
    org/apache/felix/bundlerepository/impl/DataModelHelperImpl.class \
    org/apache/felix/bundlerepository/impl/PullParser.class \
    org/apache/felix/bundlerepository/impl/StaxParser.class \
    org/apache/felix/bundlerepository/impl/ResolverImpl.class \
    org/apache/felix/bundlerepository/impl/wrapper/RepositoryAdminWrapper.class \
    org/kxml2/io/KXmlParser.class \
    org/xmlpull/v1/XmlPullParser.class; do
    grep -Fx "$entry" target/jar-contents
done
unzip -p "$archive" META-INF/MANIFEST.MF > target/manifest
grep -F 'Bundle-Activator: %{artifact}.impl.Activator' target/manifest
grep -F 'DynamicImport-Package: org.apache.felix.shell' target/manifest
%if %{with tests}
test -s target/surefire-reports/TEST-%{artifact}.impl.StaxParserTest.xml
test -s target/surefire-reports/TEST-%{artifact}.impl.ResolverImplTest.xml
%endif

%files -f .mfiles
%doc doc
%license LICENSE LICENSE.kxml2 NOTICE LICENSE.xmlpull

%changelog
%autochangelog
