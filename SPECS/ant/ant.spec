# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global ant_home %{_datadir}/ant

Name:           ant
Version:        1.10.18
Release:        %autorelease
Summary:        Java build automation tool
License:        Apache-2.0
URL:            https://ant.apache.org/
VCS:            git:https://github.com/apache/ant.git
#!RemoteAsset:  sha256:a615c40df1812ddc2d7ab864b04aff4a02703a4c2da65b92fbf40b940129db33
Source0:        https://archive.apache.org/dist/ant/source/apache-ant-%{version}-src.tar.gz
BuildArch:      noarch

# Compare explicit ZIP compression levels with system zlib-ng.
# https://github.com/apache/ant/pull/239
Patch0:         2000-tests-compare-explicit-zip-compression-levels.patch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.hamcrest:hamcrest)

Requires:       coreutils
Requires:       java-devel
Requires:       sed
Requires:       which

%description
Apache Ant is a Java build tool that reads XML build files. Its tasks
compile Java sources, run tests, create archives, and automate other build
steps. Projects can extend Ant with their own tasks.

%package junit
Summary:        Apache Ant tasks for JUnit tests
Requires:       %{name} = %{version}-%{release}

%description junit
Ant tasks and test runners for JUnit 3 and JUnit 4.

%package testutil
Summary:        Apache Ant build file testing utilities
Requires:       %{name} = %{version}-%{release}

%description testutil
JUnit fixtures for configuring and running Ant build files in task tests.

%package doc
Summary:        Apache Ant user manual

%description doc
The HTML manual for Apache Ant, including its build file syntax, tasks,
and usage examples.

%prep
%autosetup -n apache-ant-%{version} -p1

# Use the JUnit dependencies supplied by the build root.
rm lib/optional/{junit-4.13.2,hamcrest-3.0}.jar
ln -s "$(xmvn-resolve junit:junit)" lib/optional/junit-4.13.2.jar
ln -s "$(xmvn-resolve org.hamcrest:hamcrest)" lib/optional/hamcrest-3.0.jar

%build
export JAVA_HOME=%{java_home}
sh ./build.sh -Doffline=true jars test-jar

# Ant builds its initial JARs with its own entry point and publishes these POMs.
%mvn_file :ant ant/ant
%mvn_file :ant-launcher ant/ant-launcher
%mvn_file :ant-junit ant/ant-junit
%mvn_file :ant-junit4 ant/ant-junit4
%mvn_file :ant-testutil ant/ant-testutil
%mvn_package :ant-testutil testutil
%mvn_package :ant-junit junit
%mvn_package :ant-junit4 junit
%mvn_artifact src/etc/poms/pom.xml
%mvn_artifact src/etc/poms/ant/pom.xml build/lib/ant.jar
%mvn_artifact src/etc/poms/ant-launcher/pom.xml build/lib/ant-launcher.jar
%mvn_artifact src/etc/poms/ant-junit/pom.xml build/lib/ant-junit.jar
%mvn_artifact src/etc/poms/ant-junit4/pom.xml build/lib/ant-junit4.jar
%mvn_artifact src/etc/poms/ant-testutil/pom.xml build/lib/ant-testutil.jar

%install
%mvn_install
install -d %{buildroot}%{ant_home}/bin %{buildroot}%{ant_home}/lib %{buildroot}%{_bindir}
install -pm 0755 src/script/ant src/script/antRun %{buildroot}%{ant_home}/bin/
# Ant resolves relative links using the path from the caller, including /bin/ant.
ln -s %{ant_home}/bin/ant %{buildroot}%{_bindir}/ant
for artifact in ant ant-launcher ant-junit ant-junit4; do
    ln -rs %{buildroot}%{_javadir}/ant/"$artifact.jar" "%{buildroot}%{ant_home}/lib/$artifact.jar"
done
for artifact in ant-imageio ant-swing; do
    install -pm 0644 "build/lib/$artifact.jar" "%{buildroot}%{ant_home}/lib/"
done

%check
export JAVA_HOME=%{java_home}
sh ./build.sh -Doffline=true run-tests

%files -f .mfiles
%doc README WHATSNEW
%license LICENSE NOTICE
%{_bindir}/ant
%dir %{ant_home}
%{ant_home}/bin/
%dir %{ant_home}/lib
%{ant_home}/lib/ant.jar
%{ant_home}/lib/ant-launcher.jar
%{ant_home}/lib/ant-imageio.jar
%{ant_home}/lib/ant-swing.jar

%files junit -f .mfiles-junit
%{ant_home}/lib/ant-junit.jar
%{ant_home}/lib/ant-junit4.jar

%files testutil -f .mfiles-testutil

%files doc
%doc manual
%license LICENSE NOTICE

%changelog
%autochangelog
