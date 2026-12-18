# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jvm-attach-api
Version:        1.5
Release:        %autorelease
Summary:        JVM process and performance counter access for Java
License:        Apache-2.0
URL:            https://github.com/gridkit/jvm-attach
VCS:            git:https://github.com/gridkit/jvm-attach.git
#!RemoteAsset:  sha256:a3223d85a7eafe25c87d78248f453b91e2fb9d2a2a190266984ca91541ffcc49
Source0:        https://codeload.github.com/gridkit/jvm-attach/tar.gz/refs/tags/jvm-attach-api-%{version}#/jvm-attach-api-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
GridKit provides views of JVM performance counters, process discovery
and utility classes based on the JDK Attach API. Druid reads JStatData
from the performance data exported by the running JVM.

%prep
%autosetup -n jvm-attach-jvm-attach-api-%{version}

%pom_remove_parent
%pom_xpath_inject /pom:project '<groupId>org.gridkit.lab</groupId>'
# Use the read-only Perf API supplied by the system JDK instead of the
# old sun.misc and jdk.internal signature sources.
sed -i -e '/private static PerfInstrumentation attach(/,/^\s*}\s*$/ {
    /try {/d; /^\s*}\s*$/d
    s/sun.misc.Perf.getPerf().attach(pid, "r")/jdk.internal.perf.Perf.getPerf().attach(pid)/
}' -e '/catch(NoClassDefFoundError e)/,/^\s*}\s*$/d' \
    src/main/java/org/gridkit/lab/jvm/perfdata/JStatData.java

%build
mkdir classes
find src/main/java/org -name '*.java' | sort > sources
javac --add-modules jdk.attach \
    --add-exports java.base/jdk.internal.perf=ALL-UNNAMED \
    --add-exports jdk.attach/sun.tools.attach=ALL-UNNAMED \
    --add-exports java.management/sun.management.counter=ALL-UNNAMED \
    --add-exports java.management/sun.management.counter.perf=ALL-UNNAMED \
    -cp "$(build-classpath slf4j-1.7/slf4j-api)" -d classes @sources
jar --create --file jvm-attach-api.jar -C classes .
%mvn_artifact pom.xml jvm-attach-api.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
