# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global derby_java_release 21

Name:           derby
Version:        10.17.1.0
Release:        %autorelease
Summary:        Apache Derby relational database and JDBC drivers
License:        Apache-2.0
URL:            https://db.apache.org/derby/
VCS:            git:https://github.com/apache/derby.git
#!RemoteAsset:  sha256:7f8581d16b8815f6e2799620e7f109abd5a44e4979558a033ee3ba1280ec8739
Source0:        https://archive.apache.org/dist/db/derby/db-derby-%{version}/db-derby-%{version}-src.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Adapt the SQL and ij parsers to the system JavaCC generator.
Patch0:         2000-support-javacc-7.patch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(javax.servlet:javax.servlet-api)
BuildRequires:  mvn(net.java.dev.javacc:javacc)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.osgi:org.osgi.framework)

%description
Apache Derby is a relational database written in Java. This package
includes the embedded engine, network server and client, JDBC drivers,
database tools and localized messages.

%prep
%autosetup -p1 -n db-derby-%{version}-src
find . -type f -name '*.jar' -delete

# Use the system APIs, disable the JUnit download and compile against Java 21.
sed -i -e 's/,install_junit,/,/' \
       -e 's/felixStubs,shared,engine_parser/shared,engine_parser/' \
       -e 's/source="${min.version}"/release="%{derby_java_release}"/' \
       -e '/target="${min.version}"/d' build.xml
# The catalog generator loads engine classes that also depend on derbyshared.
sed -i '/target name="class_size_catalog"/,/<\/target>/s/${out.build.dir}:${out.engine.dir}/&:${out.shared.dir}/' build.xml
sed -i 's/geronimo\.spec\.servlet/javax.servlet.api/' java/org.apache.derby.server/module-info.java

# Ant builds the distribution. Maven uses the POMs for the released artifacts.
%pom_remove_parent maven2
%pom_disable_module optionaltools maven2
%pom_disable_module war maven2
sed -i 's/ALPHA_VERSION/%{version}/g' maven2/pom.xml maven2/*/pom.xml

%build
# Apache Derby 10.17.1.0 was released from Subversion revision 1913217.
%ant -Dsanity=false -Dchangenumber=1913217 \
    -Djavacc="$(xmvn-resolve -c net.java.dev.javacc:javacc)" \
    -Dosgi="$(xmvn-resolve -c org.osgi:org.osgi.framework)" \
    -Dservlet24="$(xmvn-resolve -c javax.servlet:javax.servlet-api)" \
    drda versioninfo localeinfo derbysharedjar derbyjar derbynetjar \
    derbyclientjar derbytoolsjar derbylocalejars

%mvn_artifact -Dtype=pom maven2/pom.xml
%mvn_artifact -DrequiresJava=%{derby_java_release} maven2/commons/pom.xml jars/insane/derbyshared.jar
%mvn_artifact -DrequiresJava=%{derby_java_release} maven2/engine/pom.xml jars/insane/derby.jar
%mvn_artifact -DrequiresJava=%{derby_java_release} maven2/tools/pom.xml jars/insane/derbytools.jar
%mvn_artifact -DrequiresJava=%{derby_java_release} maven2/client/pom.xml jars/insane/derbyclient.jar
%mvn_artifact -DrequiresJava=%{derby_java_release} maven2/net/pom.xml jars/insane/derbynet.jar
for locale in maven2/derbyLocale_*; do
    %mvn_artifact -DrequiresJava=%{derby_java_release} "$locale/pom.xml" "jars/insane/${locale##*/}.jar"
done

%files -f .mfiles
%doc README RELEASE-NOTES.html
%license LICENSE NOTICE

%changelog
%autochangelog
