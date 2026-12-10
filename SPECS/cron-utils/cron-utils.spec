# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           cron-utils
Version:        9.2.1
Release:        %autorelease
Summary:        Cron expression parser and scheduler utility library
License:        Apache-2.0
URL:            https://github.com/jmrozanec/cron-utils
VCS:            git:https://github.com/jmrozanec/cron-utils.git
#!RemoteAsset:  sha256:64f0bbedcf543be22d73b891e02f5bb9e95157beebb1cb8ee3f64209e30c1161
Source0:        %{maven_central_mirror}/com/cronutils/cron-utils/%{version}/cron-utils-%{version}-sources.jar
Source1:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Cron expression parsing utilities used by the Hive metastore for scheduled
housekeeping. The optional Bean Validation annotation integration is omitted;
Hive validates cron expressions through the cron-utils parser API.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p %{SOURCE1} LICENSE
rm -f com/cronutils/validation/Cron.java com/cronutils/validation/CronValidator.java
cat > cron-utils.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.cronutils</groupId><artifactId>cron-utils</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>org.slf4j</groupId><artifactId>slf4j-api</artifactId><version>2.0.17</version></dependency></dependencies></project>
POM
%mvn_artifact cron-utils.pom target/cron-utils.jar

%build
install -d target/classes
slf4j=$(xmvn-resolve org.slf4j:slf4j-api)
find com -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 11 -encoding UTF-8 -cp "$slf4j" -d target/classes @target/sources
find com -type f ! -name '*.java' ! -name '*.class' -print | while read -r f; do
    install -D "$f" "target/classes/$f"
done
jar --create --file target/cron-utils.jar -C target/classes .

%install
%mvn_install

%check
jar tf target/cron-utils.jar | grep -Fx 'com/cronutils/parser/CronParser.class'
jar tf target/cron-utils.jar | grep -Fx 'com/cronutils/CronUtilsI18N_en.properties'
slf4j=$(xmvn-resolve org.slf4j:slf4j-api)
cat > TestCron.java <<'JAVA'
import com.cronutils.model.CronType;
import com.cronutils.model.definition.CronDefinitionBuilder;
import com.cronutils.parser.CronParser;
public class TestCron {
  public static void main(String[] args) {
    CronParser parser = new CronParser(CronDefinitionBuilder.instanceDefinitionFor(CronType.QUARTZ));
    parser.parse("0 0 12 * * ?").validate();
  }
}
JAVA
javac -cp "target/cron-utils.jar:$slf4j" TestCron.java
java -cp "target/cron-utils.jar:$slf4j:." TestCron

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
