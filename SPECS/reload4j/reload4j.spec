# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           reload4j
Version:        1.2.25
Release:        %autorelease
Summary:        Reloaded log4j 1.x implementation
License:        Apache-2.0
URL:            https://reload4j.qos.ch/
#!RemoteAsset:  sha256:2efc56cc6e7b463f2718a2e8f6e44347b195ed18afe707a222392ca1e653e097
Source0:        https://maven.aliyun.com/repository/central/ch/qos/reload4j/reload4j/%{version}/reload4j-%{version}-sources.jar
Source1:        reload4j.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Reload4j is a maintained fork of the log4j 1.x API and implementation.  This
package builds the core logging implementation from upstream sources.  The
optional JMS and SMTP appenders are omitted because their Java EE service APIs
are not part of the offline build closure.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
rm -f org/apache/log4j/net/JMSAppender.java     org/apache/log4j/net/JMSSink.java     org/apache/log4j/net/SMTPAppender.java     org/apache/log4j/or/jms/MessageRenderer.java

%build
install -d target/classes
find . -path './META-INF' -prune -o -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/reload4j.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/reload4j.jar

%install
%mvn_install

%check
jar tf target/reload4j.jar | grep -Fx 'org/apache/log4j/FileAppender.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
