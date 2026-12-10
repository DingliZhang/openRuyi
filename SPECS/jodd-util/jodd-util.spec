# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jodd-util
Version:        6.0.0
Release:        %autorelease
Summary:        Jodd utility Java library
License:        BSD-2-Clause
URL:            https://github.com/oblac/jodd-util
VCS:            git:https://github.com/oblac/jodd-util.git
#!RemoteAsset:  sha256:be3eb0b4906c35fc7b86bf621017c2acb5d2570ddd24de4870cb66b1f6fd02db
Source0:        %{maven_central_mirror}/org/jodd/jodd-util/%{version}/jodd-util-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Jodd utility classes used by Apache Hive timestamp and replication code. This
package builds the upstream Java sources for the offline Maven repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cat > jodd-util.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.jodd</groupId><artifactId>jodd-util</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact jodd-util.pom target/jodd-util.jar

%build
install -d target/classes
find . -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
jar --create --file target/jodd-util.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/jodd-util.jar | grep -Fx 'jodd/util/StringUtil.class'
cat > TestJoddUtil.java <<'JAVA'
import jodd.util.StringUtil;
public class TestJoddUtil {
  public static void main(String[] args) {
    if (!StringUtil.isNotEmpty("x") || !"bc".equals(StringUtil.substring("abcd", 1, 3))) {
      throw new AssertionError("Jodd utility smoke test failed");
    }
  }
}
JAVA
javac -cp target/jodd-util.jar TestJoddUtil.java
java -cp target/jodd-util.jar:. TestJoddUtil

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
