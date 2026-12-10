# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           open-json
Version:        1.8
Release:        %autorelease
Summary:        Small JSON parser and writer library
License:        Apache-2.0
URL:            https://github.com/tdunning/open-json
VCS:            git:https://github.com/tdunning/open-json.git
#!RemoteAsset:  sha256:9040c30e8c50c42708991f088470567c503a8b513bedf620542bc3889eca3bdc
Source0:        %{maven_central_mirror}/com/tdunning/json/%{version}/json-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Open JSON is a small JSON parser and writer library used by Hive execution
explain output. The artifact keeps the upstream Maven coordinate
com.tdunning:json.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
cat > json.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.tdunning</groupId>
  <artifactId>json</artifactId>
  <version>1.8</version>
  <packaging>jar</packaging>
</project>
POM

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/json.jar -C target/classes .
%mvn_artifact json.pom target/json.jar

%install
%mvn_install

%check
jar tf target/json.jar | grep -Fx 'org/json/JSONObject.class'
cat > target/TestJson.java <<'EOF_TEST'
import org.json.JSONObject;
public class TestJson {
  public static void main(String[] args) throws Exception {
    if (new JSONObject("{\"a\":2}").getInt("a") != 2) {
      throw new AssertionError("JSON parse failed");
    }
  }
}
EOF_TEST
javac -cp target/json.jar -d target target/TestJson.java
java -cp target:target/json.jar TestJson

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
