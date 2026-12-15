# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           blockhound
Version:        1.0.14.RELEASE
Release:        %autorelease
Summary:        Java agent for detecting blocking calls on non-blocking threads
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/reactor/BlockHound
VCS:            git:https://github.com/reactor/BlockHound.git
#!RemoteAsset:  sha256:2d00ca6dc6543ffbf99bf74f0ce186c35d3e83e3d8b08a08a4bc9e6db3c3753c
Source0:        https://codeload.github.com/reactor/BlockHound/tar.gz/refs/tags/%{version}#/BlockHound-%{version}.tar.gz
#!RemoteAsset:  sha256:7b32df36bf27df6de2e79341ca0ff1f7bb3f10ecfe5878b6d2826b7b4972e0d4
Source1:        https://maven.aliyun.com/repository/central/io/projectreactor/tools/%{name}/%{version}/%{name}-%{version}.pom
# The optional integrations compile against the marker interfaces from
# the two compileOnly dependencies specified in agent/build.gradle.
#!RemoteAsset:  sha256:77567cb8c260da0c24aa5c2ad596fca9661a4dec24764287f1ad2b29ccf52419
Source2:        https://raw.githubusercontent.com/reactor/reactor-core/v3.2.5.RELEASE/reactor-core/src/main/java/reactor/core/scheduler/NonBlocking.java
#!RemoteAsset:  sha256:20cb9a5782f3b0e4d7cc9ba04b17efd700c8f4bf399d1cf2b40782679461898e
Source3:        https://raw.githubusercontent.com/ReactiveX/RxJava/v2.2.18/src/main/java/io/reactivex/internal/schedulers/NonBlockingThread.java
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -i
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -f
BuildOption(build):  agent/pom.xml
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(com.google.auto.service:auto-service)
BuildRequires:  mvn(com.google.auto.service:auto-service-annotations)
BuildRequires:  mvn(net.bytebuddy:byte-buddy)
BuildRequires:  mvn(net.bytebuddy:byte-buddy-agent)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
Provides:       bundled(byte-buddy)
Provides:       bundled(byte-buddy-agent)

%description
BlockHound instruments JVM classes to detect blocking calls from threads
designated as non-blocking. It includes a Java agent and an integration API
that libraries use to register their thread policies.

%prep
%autosetup -n BlockHound-%{version}
rm -rf gradle/wrapper
cp -p %{SOURCE1} agent/pom.xml
cp -p %{_licensedir}/byte-buddy/LICENSE LICENSE.byte-buddy
cp -p %{_licensedir}/byte-buddy/NOTICE NOTICE.byte-buddy
%pom_add_dep com.google.auto.service:auto-service-annotations:any:provided agent
%pom_add_dep com.google.auto.service:auto-service:any:provided agent
%pom_add_dep net.bytebuddy:byte-buddy agent
%pom_add_dep net.bytebuddy:byte-buddy-agent agent
%pom_add_plugin :maven-compiler-plugin agent '
  <configuration>
    <annotationProcessors>
      <annotationProcessor>com.google.auto.service.processor.AutoServiceProcessor</annotationProcessor>
    </annotationProcessors>
  </configuration>'
# Keep the agent self-contained with the relocations used by shadowJar.
%pom_add_plugin :maven-shade-plugin agent '
  <executions>
    <execution>
      <phase>package</phase>
      <goals><goal>shade</goal></goals>
      <configuration>
        <createDependencyReducedPom>false</createDependencyReducedPom>
        <filters>
          <filter>
            <artifact>*:*</artifact>
            <excludes>
              <exclude>META-INF/versions/**</exclude>
              <exclude>META-INF/maven/**</exclude>
              <exclude>reactor/core/**</exclude>
              <exclude>io/reactivex/**</exclude>
            </excludes>
          </filter>
        </filters>
        <relocations>
          <relocation>
            <pattern>net.bytebuddy</pattern>
            <shadedPattern>reactor.blockhound.shaded.net.bytebuddy</shadedPattern>
          </relocation>
        </relocations>
        <transformers>
          <transformer implementation="org.apache.maven.plugins.shade.resource.ManifestResourceTransformer">
            <manifestEntries>
              <Automatic-Module-Name>reactor.blockhound</Automatic-Module-Name>
              <Premain-Class>reactor.blockhound.BlockHound</Premain-Class>
              <Can-Retransform-Classes>true</Can-Retransform-Classes>
              <Can-Set-Native-Method-Prefix>true</Can-Set-Native-Method-Prefix>
              <Can-Redefine-Classes>true</Can-Redefine-Classes>
            </manifestEntries>
          </transformer>
        </transformers>
      </configuration>
    </execution>
  </executions>'

%build -p
# These types are provided by Reactor and RxJava at run time.
javac --release 8 -d agent/target/classes %{SOURCE2} %{SOURCE3}

%build -a
%mvn_artifact %{SOURCE1} agent/target/%{name}-%{version}.jar

%files -f .mfiles
%doc README.md
%license LICENSE LICENSE.byte-buddy NOTICE.byte-buddy

%changelog
%autochangelog
