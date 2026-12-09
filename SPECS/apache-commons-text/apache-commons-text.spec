# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-text
Version:        1.14.0
Release:        %autorelease
Summary:        Java algorithms for working with text
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-text/
VCS:            git:https://github.com/apache/commons-text.git
#!RemoteAsset:  sha256:8a95feefae657229e09c19a09ce3d11138bb4e929431f2d8cbb9ab9ff02fec17
Source0:        https://archive.apache.org/dist/commons/text/source/commons-text-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  %{_bindir}/iconv
BuildRequires:  mvn(org.apache.commons:commons-lang3) >= 3.18.0

Requires:       mvn(org.apache.commons:commons-lang3) >= 3.18.0

%description
Apache Commons Text provides algorithms for manipulating text, including
escaping, interpolation, and string similarity.

%prep
%autosetup -n commons-text-%{version}-src
iconv -f ISO-8859-1 -t UTF-8 RELEASE-NOTES.txt > RELEASE-NOTES.utf8
mv RELEASE-NOTES.utf8 RELEASE-NOTES.txt

# Keep the runtime dependency on Commons Lang while omitting upstream build profiles.
%pom_remove_parent
%pom_xpath_inject "pom:project" "<groupId>org.apache.commons</groupId>"
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:project/pom:profiles"

%build
install -d target/classes/META-INF
find src/main/java -name '*.java' -print | LC_ALL=C sort > target/sources.list
javac --release 8 -encoding ISO-8859-1 -cp "$(xmvn-resolve org.apache.commons:commons-lang3)" \
    -d target/classes @target/sources.list
install -pm 0644 LICENSE.txt NOTICE.txt target/classes/META-INF/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: org.apache.commons.text
Implementation-Title: Apache Commons Text
Implementation-Version: %{version}
MANIFEST
jar --create --file target/commons-text.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact pom.xml target/commons-text.jar

%install
%mvn_install

%check
# Exercise the installed runtime dependency through a public API.
cat > target/EscapeXml.java <<'JAVA'
import org.apache.commons.text.StringEscapeUtils;

class EscapeXml {
    public static void main(String[] args) {
        if (!"&lt;a&gt;".equals(StringEscapeUtils.escapeXml11("<a>"))) {
            throw new AssertionError("Unexpected XML escape result");
        }
    }
}
JAVA
java --class-path "target/commons-text.jar:$(xmvn-resolve org.apache.commons:commons-lang3)" \
    target/EscapeXml.java

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
