# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           opencsv
Version:        5.9
Release:        %autorelease
Summary:        CSV parser and writer library for Java
License:        Apache-2.0
URL:            https://opencsv.sourceforge.net/
VCS:            git:https://github.com/cygri/opencsv.git
#!RemoteAsset:  sha256:50df06f4543bf42d893045187707498f486e88d1c199105c2e258cd71d364e8a
Source0:        %{maven_central_mirror}/com/opencsv/opencsv/%{version}/opencsv-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.apache.commons:commons-lang3)
BuildRequires:  mvn(org.apache.commons:commons-text)
BuildRequires:  mvn(commons-beanutils:commons-beanutils)
BuildRequires:  mvn(commons-collections:commons-collections)
BuildRequires:  mvn(commons-logging:commons-logging)
BuildRequires:  mvn(org.apache.commons:commons-collections4)

%description
OpenCSV is a CSV parser and writer library used by Hive's optional CSV serde.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > opencsv.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.opencsv</groupId>
  <artifactId>opencsv</artifactId>
  <version>5.9</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency><groupId>org.apache.commons</groupId><artifactId>commons-lang3</artifactId><version>3.19.0</version></dependency>
    <dependency><groupId>org.apache.commons</groupId><artifactId>commons-text</artifactId><version>1.14.0</version></dependency>
    <dependency><groupId>commons-beanutils</groupId><artifactId>commons-beanutils</artifactId><version>1.9.4</version></dependency>
    <dependency><groupId>org.apache.commons</groupId><artifactId>commons-collections4</artifactId><version>4.4</version></dependency>
  </dependencies>
</project>
POM

%build
cp="$(echo \
    $(xmvn-resolve org.apache.commons:commons-lang3) \
    $(xmvn-resolve org.apache.commons:commons-text) \
    $(xmvn-resolve commons-beanutils:commons-beanutils) \
    $(xmvn-resolve commons-collections:commons-collections) \
    $(xmvn-resolve commons-logging:commons-logging) \
    $(xmvn-resolve org.apache.commons:commons-collections4) | tr ' ' ':')"
install -d target/classes
find com -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$cp" -d target/classes @target/sources
jar --create --file target/opencsv.jar -C target/classes .
%mvn_artifact opencsv.pom target/opencsv.jar

%install
%mvn_install

%check
jar tf target/opencsv.jar | grep -Fx 'com/opencsv/CSVReader.class'
cat > target/TestCsv.java <<'EOF_TEST'
import com.opencsv.CSVReader;
import java.io.StringReader;
public class TestCsv {
  public static void main(String[] args) throws Exception {
    try (CSVReader reader = new CSVReader(new StringReader("a,b\n1,2\n"))) {
      reader.readNext();
      if (!"2".equals(reader.readNext()[1])) throw new AssertionError("CSV parse failed");
    }
  }
}
EOF_TEST
cp="$(echo \
    $(xmvn-resolve org.apache.commons:commons-lang3) \
    $(xmvn-resolve org.apache.commons:commons-text) \
    $(xmvn-resolve commons-beanutils:commons-beanutils) \
    $(xmvn-resolve commons-collections:commons-collections) \
    $(xmvn-resolve commons-logging:commons-logging) \
    $(xmvn-resolve org.apache.commons:commons-collections4) | tr ' ' ':')"
javac -cp "target/opencsv.jar:$cp" -d target target/TestCsv.java
java -cp "target:target/opencsv.jar:$cp" TestCsv

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
