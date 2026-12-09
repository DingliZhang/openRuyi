# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Build the core XPath engine before the XML libraries that use it.
%bcond bootstrap 1

Name:           jaxen
Version:        2.0.0
Release:        %autorelease
Summary:        XPath engine for Java
License:        BSD-3-Clause
URL:            https://github.com/jaxen-xpath/jaxen
#!RemoteAsset:  sha256:e3a8e75ccc7d4c8bd07e36f52a0c18a199188710731bcf1a38c552de90ead14c
Source0:        https://github.com/jaxen-xpath/jaxen/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
%if %{without bootstrap}
BuildRequires:  mvn(dom4j:dom4j)
BuildRequires:  mvn(org.jdom:jdom-legacy)
BuildRequires:  mvn(xom:xom)
%endif

%description
Jaxen evaluates XPath expressions over Java object models. It includes
a W3C DOM adapter and supports custom navigators, such as the JDOM 2 adapter
supplied by JDOM itself.

%prep
%autosetup

%pom_remove_parent core
%pom_xpath_inject "pom:project" "<groupId>jaxen</groupId>" core
%pom_xpath_inject "pom:project" "<version>%{version}</version>" core
%pom_remove_dep junit:junit core
%if %{with bootstrap}
# Exclude only the adapters that need external XML libraries.
rm -r core/src/java/main/org/jaxen/{dom4j,jdom,xom}
%pom_remove_dep dom4j:dom4j core
%pom_remove_dep org.jdom:jdom-legacy core
%pom_remove_dep xom:xom core
%endif

%build
install -d target/classes/META-INF
find core/src/java/main -type f -name '*.java' -print | LC_ALL=C sort > target/sources
%if %{with bootstrap}
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
%else
classpath=$(xmvn-resolve dom4j:dom4j):$(xmvn-resolve org.jdom:jdom-legacy):$(xmvn-resolve xom:xom)
javac --release 8 -encoding UTF-8 -cp "$classpath" -d target/classes @target/sources
%endif
install -pm 0644 LICENSE.txt target/classes/META-INF/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: org.jaxen
Implementation-Version: %{version}
MANIFEST
jar --create --file target/jaxen.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact core/pom.xml target/jaxen.jar

%install
%mvn_install

%check
cat > target/DomXPath.java <<'JAVA'
import javax.xml.parsers.DocumentBuilderFactory;
import org.jaxen.dom.DOMXPath;

class DomXPath {
    public static void main(String[] args) throws Exception {
        var doc = DocumentBuilderFactory.newInstance().newDocumentBuilder().newDocument();
        doc.appendChild(doc.createElement("root")).setTextContent("openRuyi");
        if (!"openRuyi".equals(new DOMXPath("string(/root)").stringValueOf(doc))) {
            throw new AssertionError("Unexpected XPath result");
        }
    }
}
JAVA
java --class-path target/jaxen.jar target/DomXPath.java

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
