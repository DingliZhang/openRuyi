# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jdom2
Version:        2.0.6.1
Release:        %autorelease
Summary:        Java object model for XML documents
License:        Saxpath
URL:            https://www.jdom.org/
VCS:            git:https://github.com/hunterhacker/jdom.git
#!RemoteAsset:  sha256:18639399104d5c57b92fd6791823a74393651e80499b67ae3067294d62df083e
Source0:        https://github.com/hunterhacker/jdom/archive/refs/tags/JDOM-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(jaxen:jaxen)

Requires:       mvn(jaxen:jaxen)

%description
JDOM 2 provides an object model for reading, editing, and writing XML in
Java. It integrates with SAX, DOM, StAX, and the Jaxen XPath engine.

%prep
%autosetup -n jdom-JDOM-%{version}

# Compile against the JDK and the installed Jaxen library.
sed -e 's/@artifactID@/jdom2/g' -e 's/@version@/%{version}/g' -e 's/@jdk@/8/g' \
    -e '/@license@/d' maven/maven.pom > pom.xml
%pom_change_dep jaxen:jaxen jaxen:jaxen:2.0.0
sed -i 's/\r$//' LICENSE.txt CHANGES.txt

%build
install -d target/classes/META-INF
find core/src/java -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$(xmvn-resolve jaxen:jaxen)" -d target/classes @target/sources
install -pm 0644 LICENSE.txt target/classes/META-INF/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: org.jdom2
Implementation-Version: %{version}
MANIFEST
jar --create --file target/jdom2.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact pom.xml target/jdom2.jar

%install
%mvn_install

%check
cat > target/JdomXPath.java <<'JAVA'
import org.jdom2.Document;
import org.jdom2.Element;
import org.jdom2.filter.Filters;
import org.jdom2.xpath.XPathFactory;

class JdomXPath {
    public static void main(String[] args) {
        var doc = new Document(new Element("root"));
        doc.getRootElement().addContent(new Element("entry").setText("openRuyi"));
        var entry = XPathFactory.instance().compile("/root/entry", Filters.element()).evaluateFirst(doc);
        if (entry == null || !"openRuyi".equals(entry.getText())) {
            throw new AssertionError("Unexpected XPath result");
        }
    }
}
JAVA
java --class-path "target/jdom2.jar:$(xmvn-resolve jaxen:jaxen)" target/JdomXPath.java

%files -f .mfiles
%doc CHANGES.txt README.md
%license LICENSE.txt

%changelog
%autochangelog
