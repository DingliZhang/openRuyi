# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           joda-time
Version:        2.13.0
Release:        %autorelease
Summary:        Java date and time library
License:        Apache-2.0
URL:            https://www.joda.org/joda-time/
VCS:            git:https://github.com/JodaOrg/joda-time.git
#!RemoteAsset:  sha256:01b8181284ec774ac34ae3b831c6c9c1750c6e9760df8a9560d58e3849dafb1c
Source0:        %{maven_central_mirror}/joda-time/joda-time/%{version}/joda-time-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.joda:joda-convert)

%description
Joda-Time provides a quality replacement for the Java date and time classes.
The build compiles the upstream IANA time-zone source files so the resulting
jar contains the runtime time-zone database.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE.txt LICENSE.txt
cp -p META-INF/NOTICE.txt NOTICE.txt
cat > joda-time.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>joda-time</groupId>
  <artifactId>joda-time</artifactId>
  <version>2.13.0</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency>
      <groupId>org.joda</groupId>
      <artifactId>joda-convert</artifactId>
      <version>2.2.3</version>
    </dependency>
  </dependencies>
</project>
POM

%build
convert=$(xmvn-resolve org.joda:joda-convert)
install -d target/classes target/tzdata
find org -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -cp "$convert" -d target/classes @target/sources
java -cp "target/classes:$convert" org.joda.time.tz.ZoneInfoCompiler \
    -src org/joda/time/tz/src -dst target/tzdata \
    africa antarctica asia australasia backward etcetera europe northamerica southamerica
install -d target/classes/org/joda/time/tz/data
cp -a target/tzdata/. target/classes/org/joda/time/tz/data/
jar --create --file target/joda-time.jar -C target/classes .
%mvn_artifact joda-time.pom target/joda-time.jar

%install
%mvn_install

%check
jar tf target/joda-time.jar | grep -Fx 'org/joda/time/DateTimeZone.class'
jar tf target/joda-time.jar | grep -Fx 'org/joda/time/tz/data/ZoneInfoMap'
cat > target/TestJoda.java <<'EOF_TEST'
import org.joda.time.DateTimeZone;
public class TestJoda {
  public static void main(String[] args) {
    if (!"Asia/Shanghai".equals(DateTimeZone.forID("Asia/Shanghai").getID())) {
      throw new AssertionError("time-zone database unavailable");
    }
  }
}
EOF_TEST
javac -cp "target/joda-time.jar:$(xmvn-resolve org.joda:joda-convert)" -d target target/TestJoda.java
java -cp "target:target/joda-time.jar:$(xmvn-resolve org.joda:joda-convert)" TestJoda

%files -f .mfiles
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
