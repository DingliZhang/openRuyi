# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-exec
Version:        1.4.0
Release:        %autorelease
Summary:        Java library for executing external processes
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-exec/
VCS:            git:https://github.com/apache/commons-exec.git
#!RemoteAsset:  sha256:6f97b2eda8a2a18704a197f5ab6623cb22d423480ce2b1f4a74871bb015daa60
Source0:        https://archive.apache.org/dist/commons/exec/source/commons-exec-%{version}-src.tar.gz
Source1:        commons-exec.mf
Source2:        module-info.java
BuildArch:      noarch
BuildSystem:    maven
# Exercise the Unix watchdog without ping, sudo or a terminal.
Patch2000:      2000-use-offline-watchdog-fixtures.patch

BuildOption(build):  -j -- -Dmaven.compiler.release=8
BuildOption(build):  -Dorg.apache.commons.exec.lenient=false -Dorg.apache.commons.exec.debug=true

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit-platform)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires:  mvn(org.junit.jupiter:junit-jupiter-engine)

%description
Apache Commons Exec provides command parsing, stream handling, process
timeouts, and synchronous and asynchronous execution of external programs.

%prep
%autosetup -n commons-exec-%{version}-src -p1

# The distribution builds the release JAR and its module descriptor directly.
%pom_remove_parent
%pom_xpath_inject pom:project '<groupId>org.apache.commons</groupId>'
%pom_change_dep org.junit.jupiter:junit-jupiter-api org.junit.jupiter:junit-jupiter-api:5.9.3:test
%pom_change_dep org.junit.jupiter:junit-jupiter-engine org.junit.jupiter:junit-jupiter-engine:5.9.3:test
%pom_remove_dep org.junit-pioneer:junit-pioneer
# The same strict and debug properties are supplied by BuildOption.
for test in DefaultExecutorTest LogOutputStreamTest StandAloneTest; do
    sed -i '/^import org.junitpioneer.jupiter.SetSystemProperty;/d; /^@SetSystemProperty(/d' \
        "src/test/java/org/apache/commons/exec/$test.java"
done
chmod +x src/test/bin/*.sh

install -Dpm 0644 LICENSE.txt src/main/resources/META-INF/LICENSE.txt
install -Dpm 0644 NOTICE.txt src/main/resources/META-INF/NOTICE.txt
cp -p %{SOURCE1} bundle.mf
%pom_xpath_inject pom:project/pom:build/pom:plugins/pom:plugin[pom:artifactId=\"'maven-jar-plugin'\"]/pom:configuration/pom:archive \
    '<manifestFile>bundle.mf</manifestFile>'

%build -a
install -d target/module
javac --release 9 --module-version %{version} \
    --patch-module org.apache.commons.exec=target/classes \
    -d target/module %{SOURCE2}
jar --update --file target/commons-exec-%{version}.jar \
    --release 9 -C target/module module-info.class

%check
jar --describe-module --file target/commons-exec-%{version}.jar --release 9 > target/module-description
grep -Fx 'exports org.apache.commons.exec' target/module-description
grep -Fx 'exports org.apache.commons.exec.launcher' target/module-description
test -s target/surefire-reports/TEST-org.apache.commons.exec.DefaultExecutorTest.xml

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
