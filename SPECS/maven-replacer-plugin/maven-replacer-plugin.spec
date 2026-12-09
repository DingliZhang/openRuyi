# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           maven-replacer-plugin
Version:        1.5.3
Release:        %autorelease
Summary:        Maven plugin for token and regex replacement in files
License:        Apache-2.0
URL:            https://github.com/jdenglund/maven-replacer-plugin
VCS:            git:https://github.com/jdenglund/maven-replacer-plugin.git
#!RemoteAsset:  sha256:32b81704f30d10cd845788ac8107001345673f760fed491ac3174517caa8606e
Source0:        https://maven.aliyun.com/repository/central/com/google/code/maven-replacer-plugin/replacer/%{version}/replacer-%{version}-sources.jar
#!RemoteAsset:  sha256:18c9a57ab958cd8e7b8821e7db977896a395c477bd9f16a78c3e45ef0b6aa10a
Source1:        https://maven.aliyun.com/repository/central/com/google/code/maven-replacer-plugin/replacer/%{version}/replacer-%{version}.pom
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(commons-io:commons-io)
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.maven.plugins:maven-plugin-plugin)
BuildRequires:  mvn(org.apache.maven:maven-plugin-api)

%description
The replacer Maven plugin replaces tokens and regular-expression matches in
files. Hadoop uses it to rewrite generated Protobuf sources to Hadoop's shaded
Protobuf namespace.

%prep
%autosetup -c -T
install -d src/main/java
(cd src/main/java && unzip -q %{SOURCE0})
cp -p %{SOURCE1} pom.xml
cp -p src/main/java/LICENSE.txt LICENSE

find src/main/java -type f -name '*.java' -exec sed -i \
    -e 's/org\.apache\.commons\.lang\./org.apache.commons.lang3./g' {} +
python3 - <<'PATCH'
p = 'src/main/java/com/google/code/maven_replacer_plugin/XPathReplacer.java'
s = open(p).read()
s = s.replace('import javax.xml.transform.Transformer;\n', 'import javax.xml.transform.OutputKeys;\nimport javax.xml.transform.Transformer;\n')
s = s.replace('import org.apache.xml.serialize.OutputFormat;\nimport org.apache.xml.serialize.XMLSerializer;\n', '')
old = '''\tprivate String writeXml(Document doc) throws Exception {
\t\tOutputFormat of = new OutputFormat(doc);
\t\tof.setPreserveSpace(true);
\t\tof.setEncoding(doc.getXmlEncoding());

\t\tStringWriter sw = new StringWriter();
\t\tXMLSerializer serializer = new XMLSerializer(sw, of);
\t\tserializer.serialize(doc);
\t\treturn sw.toString();
\t}
'''
new = '''\tprivate String writeXml(Document doc) throws Exception {
\t\tif (doc.getXmlEncoding() != null) {
\t\t\ttransformer.setOutputProperty(OutputKeys.ENCODING, doc.getXmlEncoding());
\t\t}
\t\tStringWriter sw = new StringWriter();
\t\ttransformer.transform(new DOMSource(doc), new StreamResult(sw));
\t\treturn sw.toString();
\t}
'''
if old not in s:
    raise SystemExit('XPathReplacer serialization block not found')
open(p, 'w').write(s.replace(old, new))
PATCH

%pom_remove_parent
%pom_remove_plugin :dashboard-maven-plugin
%pom_remove_plugin :maven-release-plugin
%pom_remove_plugin :maven-pmd-plugin
%pom_remove_dep junit:junit
%pom_remove_dep org.mockito:mockito-all
%pom_remove_dep xerces:xercesImpl
%pom_remove_dep org.hamcrest:hamcrest-all
%pom_xpath_remove "pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-plugin-plugin']/pom:executions" pom.xml
sed -i \
    -e 's|<groupId>commons-lang</groupId>|<groupId>org.apache.commons</groupId>|' \
    -e 's|<artifactId>commons-lang</artifactId>|<artifactId>commons-lang3</artifactId>|' \
    -e 's|<version>2.6</version>|<version>3.19.0</version>|' \
    -e 's|<version>3.1</version>|<version>3.9.0</version>|' \
    -e 's|<source>1.5</source>|<source>8</source>|' \
    -e 's|<target>1.5</target>|<target>8</target>|' \
    pom.xml

%build
%mvn_build -j -f -- -Dmaven.test.skip=true

%install
%mvn_install

%check
jar tf target/replacer-%{version}.jar > plugin-contents
grep -Fx 'META-INF/maven/plugin.xml' plugin-contents
unzip -p target/replacer-%{version}.jar META-INF/maven/plugin.xml | grep -F '<goal>replace</goal>'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
