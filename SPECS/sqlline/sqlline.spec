# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           sqlline
Version:        1.9.0
Release:        %autorelease
Summary:        JDBC command-line shell and script runner
License:        BSD-3-Clause
URL:            https://github.com/julianhyde/sqlline
VCS:            git:https://github.com/julianhyde/sqlline.git
#!RemoteAsset:  sha256:1c748feb35c6aa9dc49a4160b3b25af22ecb9ff68db217fffb8a71a5c6a65ce6
Source0:        %{maven_central_mirror}/sqlline/sqlline/%{version}/sqlline-%{version}-sources.jar
Source1:        LICENSE
Patch1:         0001-omit-advanced-interactive-commands.patch
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.jline:jline)

%description
SqlLine is a JDBC command-line shell and script runner. The Hive metastore
schema tool uses it for non-interactive SQL script execution. This bootstrap
build omits the optional interactive pager/history integration that would
require JLine's editor, tmux, and charset-detection closure.

%prep
%autosetup -c -T -N
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
patch -p1 < %{PATCH1}
cat > sqlline.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>sqlline</groupId><artifactId>sqlline</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.jline</groupId><artifactId>jline</artifactId><version>3.29.0</version></dependency></dependencies></project>
POM
%mvn_artifact sqlline.pom target/sqlline.jar

%build
install -d target/classes
JLINE=$(xmvn-resolve org.jline:jline)
find sqlline -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -cp "$JLINE" -d target/classes @target/sources
find sqlline -type f ! -name '*.java' ! -name '*.class' -print | while read -r f; do
    install -D "$f" "target/classes/$f"
done
jar --create --file target/sqlline.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/sqlline.jar | grep -Fx 'sqlline/SqlLine.class'
jar tf target/sqlline.jar | grep -Fx 'sqlline/manual.txt'
JLINE=$(xmvn-resolve org.jline:jline)
cat > TestSqlLine.java <<'JAVA'
import sqlline.SqlLine;
public class TestSqlLine {
  public static void main(String[] args) {
    if (new SqlLine() == null) throw new AssertionError("SqlLine construction failed");
  }
}
JAVA
javac -cp "target/sqlline.jar:$JLINE" TestSqlLine.java
java -cp "target/sqlline.jar:$JLINE:." TestSqlLine

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
