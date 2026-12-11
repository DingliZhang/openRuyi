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
Source1:        EscapeXml.java
Source2:        module-info.java
BuildArch:      noarch
BuildSystem:    maven

# Restore the upstream suite once Commons Parent, Jupiter, Commons RNG,
# Byte Buddy, JMH, and the Java 25 scripting test dependencies are built.
BuildOption(build):  -j -f
BuildOption(build):  -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=ISO-8859-1
BuildRequires:  glibc
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.commons:commons-lang3) >= 3.18.0

%description
Apache Commons Text provides algorithms for manipulating text, including
escaping, interpolation, and string similarity.

%prep
%autosetup -n commons-text-%{version}-src
iconv -f ISO-8859-1 -t UTF-8 RELEASE-NOTES.txt > RELEASE-NOTES.utf8
mv RELEASE-NOTES.utf8 RELEASE-NOTES.txt
install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -pm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt

# Expand the inherited coordinates while the parent and test stack are built.
%pom_remove_parent
%pom_xpath_inject 'pom:project' '<groupId>org.apache.commons</groupId>'
%pom_xpath_remove "pom:project/pom:dependencies/pom:dependency[pom:scope='test']"
%pom_xpath_remove "pom:project/pom:profiles/pom:profile[starts-with(pom:id, 'java-')]"
%pom_xpath_remove "pom:execution[pom:goals/pom:goal='test-jar']"

# Match the public module and OSGi headers built by the release parent.
%pom_xpath_inject 'pom:archive/pom:manifestEntries' '
<Multi-Release>true</Multi-Release>
<Bundle-ManifestVersion>2</Bundle-ManifestVersion>
<Bundle-Name>Apache Commons Text</Bundle-Name>
<Bundle-SymbolicName>org.apache.commons.text</Bundle-SymbolicName>
<Bundle-Vendor>The Apache Software Foundation</Bundle-Vendor>
<Bundle-Version>%{version}</Bundle-Version>
<Bundle-DocURL>https://commons.apache.org/proper/commons-text/</Bundle-DocURL>
<Bundle-License>https://www.apache.org/licenses/LICENSE-2.0.txt</Bundle-License>
<Export-Package>org.apache.commons.text;version="%{version}";uses:="org.apache.commons.text.lookup,org.apache.commons.text.matcher,org.apache.commons.text.translate",org.apache.commons.text.diff;version="%{version}",org.apache.commons.text.io;version="%{version}";uses:="org.apache.commons.text",org.apache.commons.text.lookup;version="%{version}",org.apache.commons.text.matcher;version="%{version}",org.apache.commons.text.numbers;version="%{version}",org.apache.commons.text.similarity;version="%{version}",org.apache.commons.text.translate;version="%{version}"</Export-Package>
<Import-Package>org.apache.commons.lang3;version="3.18.0",org.apache.commons.lang3.function;version="3.18.0",org.apache.commons.lang3.time;version="3.18.0",java.io,java.lang,java.lang.invoke,java.lang.reflect,java.net,java.nio,java.nio.charset,java.nio.file,java.text,java.util,java.util.concurrent,java.util.function,java.util.regex,java.util.stream,javax.script,javax.xml.xpath,org.xml.sax</Import-Package>
<Require-Capability>osgi.ee;filter:="(&amp;(osgi.ee=JavaSE)(version=1.8))"</Require-Capability>'

%build -p
commons_lang=$(xmvn-resolve org.apache.commons:commons-lang3)
javac --release 9 --module-version %{version} --module-path "$commons_lang" \
    --patch-module org.apache.commons.text=src/main/java -d module-classes %{SOURCE2}
install -Dpm 0644 module-classes/module-info.class \
    src/main/resources/META-INF/versions/9/module-info.class

%check
commons_lang=$(xmvn-resolve org.apache.commons:commons-lang3)
commons_text="$PWD/target/commons-text-%{version}.jar"
jar --describe-module --file "$commons_text" --release 9 > module.txt
grep -F 'org.apache.commons.text@%{version}' module.txt
for required in java.scripting java.xml org.apache.commons.lang3; do
    grep -Fx "requires $required" module.txt
done

mkdir -p jar-check
(
    cd jar-check
    jar xf "$commons_text" META-INF/MANIFEST.MF
    grep -F 'Bundle-SymbolicName: org.apache.commons.text' META-INF/MANIFEST.MF
    grep -F 'Export-Package: org.apache.commons.text' META-INF/MANIFEST.MF
    grep -F 'Import-Package: org.apache.commons.lang3' META-INF/MANIFEST.MF
    grep -F 'Multi-Release: true' META-INF/MANIFEST.MF
)
install -Dpm 0644 %{SOURCE1} jar-check/probe/EscapeXml.java
java --module-path "$commons_text:$commons_lang" --add-modules org.apache.commons.text jar-check/probe/EscapeXml.java

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
