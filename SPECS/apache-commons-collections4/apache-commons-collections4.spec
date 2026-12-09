# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-collections4
Version:        4.4
Release:        %autorelease
Summary:        Additional Java collection types and utilities
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
VCS:            git:https://github.com/apache/commons-collections.git
#!RemoteAsset:  sha256:2af935fa71a47c3bcd43ae8fb49526ca2035ae027bfeb758d16fee2d8b010a60
Source0:        https://archive.apache.org/dist/commons/collections/source/commons-collections4-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.hamcrest:hamcrest)

%description
Apache Commons Collections adds collection interfaces and implementations,
iterators, comparators, and utilities to the Java Collections Framework.

%prep
%autosetup -n commons-collections4-%{version}-src
sed -i 's/\r$//' RELEASE-NOTES.txt

# This standalone library has no dependencies for its compiled classes.
%pom_remove_parent
%pom_xpath_inject "pom:project" "<groupId>org.apache.commons</groupId>"
%pom_xpath_remove "pom:project/pom:dependencies"
%pom_xpath_remove "pom:project/pom:profiles"

%build
install -d target/classes/META-INF
find src/main/java -name '*.java' -print | LC_ALL=C sort > target/sources.list
javac --release 8 -encoding UTF-8 -d target/classes @target/sources.list
install -pm 0644 LICENSE.txt NOTICE.txt target/classes/META-INF/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: org.apache.commons.collections4
Implementation-Title: Apache Commons Collections
Implementation-Version: %{version}
MANIFEST
jar --create --file target/commons-collections4.jar --manifest target/manifest.mf \
    -C target/classes .
%mvn_artifact pom.xml target/commons-collections4.jar

%install
%mvn_install

%check
test_class=org.apache.commons.collections4.ComparatorUtilsTest
test_jar_path="target/commons-collections4.jar:$(xmvn-resolve junit:junit):$(xmvn-resolve org.hamcrest:hamcrest)"
install -d target/test-classes
javac -encoding UTF-8 -cp "$test_jar_path" -d target/test-classes \
    src/test/java/org/apache/commons/collections4/ComparatorUtilsTest.java
java -cp "$test_jar_path:target/test-classes" org.junit.runner.JUnitCore "$test_class"

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
