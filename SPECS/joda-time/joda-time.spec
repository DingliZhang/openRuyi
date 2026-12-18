# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           joda-time
Version:        2.14.0
Release:        %autorelease
Summary:        Java date and time library
License:        Apache-2.0
URL:            https://www.joda.org/joda-time/
VCS:            git:https://github.com/JodaOrg/joda-time.git
#!RemoteAsset:  sha256:641a3a390a22acad0d116c331d3a1e2e51e1f897beeab10f3cd7ec4e369dab6d
Source0:        https://codeload.github.com/JodaOrg/%{name}/tar.gz/refs/tags/v%{version}#/%{name}-v%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires:  mvn(org.joda:joda-convert)

%description
Joda-Time implements calendar systems, time zones, intervals, durations
and date and time formatting for Java applications.

%prep
%autosetup
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_xpath_remove "pom:profile[pom:id='attach-additional-javadoc']"
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :clirr-maven-plugin

# Exec tests the JUL binding, whose build needs Joda-Time through the
# reload4j and H2 test dependencies. Run the same time zone compiler in Ant.
%pom_remove_plugin :exec-maven-plugin
%pom_add_plugin :maven-antrun-plugin . '
  <executions>
    <execution>
      <id>compile-tzdb</id>
      <phase>compile</phase>
      <goals><goal>run</goal></goals>
      <configuration>
        <target>
          <java classname="org.joda.time.tz.ZoneInfoCompiler" fork="true" failonerror="true">
            <classpath refid="maven.compile.classpath"/>
            <sysproperty key="org.joda.time.DateTimeZone.Provider" value="org.joda.time.tz.UTCProvider"/>
            <arg value="-src"/>
            <arg value="${project.build.sourceDirectory}/org/joda/time/tz/src"/>
            <arg value="-dst"/>
            <arg value="${project.build.outputDirectory}/org/joda/time/tz/data"/>
            <arg value="africa"/>
            <arg value="antarctica"/>
            <arg value="asia"/>
            <arg value="australasia"/>
            <arg value="europe"/>
            <arg value="northamerica"/>
            <arg value="southamerica"/>
            <arg value="etcetera"/>
            <arg value="backward"/>
          </java>
        </target>
      </configuration>
    </execution>
  </executions>'

%files -f .mfiles
%doc README.md
%license LICENSE.txt NOTICE.txt

%changelog
%autochangelog
