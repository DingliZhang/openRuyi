# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           apache-commons-exec
Version:        1.4.0
Release:        %autorelease
Summary:        Java library for launching external processes
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-exec/
VCS:            git:https://github.com/apache/commons-exec.git
#!RemoteAsset:  sha256:6f97b2eda8a2a18704a197f5ab6623cb22d423480ce2b1f4a74871bb015daa60
Source0:        https://archive.apache.org/dist/commons/exec/source/commons-exec-%{version}-src.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

%description
Apache Commons Exec launches external processes from Java and provides
command parsing, stream handling, and process timeouts.

%prep
%autosetup -n commons-exec-%{version}-src

%pom_remove_parent
%pom_xpath_inject "pom:project" "<groupId>org.apache.commons</groupId>"
%pom_xpath_remove "pom:project/pom:dependencies"

%build
install -d target/classes/META-INF
find src/main/java -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
install -pm 0644 LICENSE.txt NOTICE.txt target/classes/META-INF/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: org.apache.commons.exec
Implementation-Title: Apache Commons Exec
Implementation-Version: %{version}
MANIFEST
jar --create --file target/commons-exec.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact pom.xml target/commons-exec.jar

%install
%mvn_install

%check
cat > target/ExecCommand.java <<'JAVA'
import org.apache.commons.exec.CommandLine;
import org.apache.commons.exec.DefaultExecutor;

class ExecCommand {
    public static void main(String[] args) throws Exception {
        int status = DefaultExecutor.builder().get().execute(new CommandLine("/usr/bin/true"));
        if (status != 0) {
            throw new AssertionError("Unexpected command exit status: " + status);
        }
    }
}
JAVA
java --class-path target/commons-exec.jar target/ExecCommand.java

%files -f .mfiles
%doc RELEASE-NOTES.txt
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
