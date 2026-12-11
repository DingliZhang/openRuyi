# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           doxia
Version:        1.11.1
Release:        %autorelease
Summary:        Apache Doxia document processing components
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/
VCS:            git:https://github.com/apache/maven-doxia.git
#!RemoteAsset:  sha256:642f5646ff2cb9d7a9ca1f20897e6db96e6fc7985b0dfa7731e10b7126503c36
Source0:        https://archive.apache.org/dist/maven/doxia/%{name}-%{version}-source-release.zip
BuildArch:      noarch
BuildSystem:    maven

# Build the independent APIs and shared fixtures before the renderer libraries.
BuildOption(build):  -j -- -pl :doxia-sink-api,:doxia-test-docs -am -DjavaVersion=8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.maven:maven-parent:pom:34)
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)
BuildRequires:  unzip

%description
Apache Doxia reads and writes markup through a common document model.
This candidate build provides the logging and sink APIs and the testing
documents shared by the Doxia reactor.

%prep
%autosetup

%pom_remove_plugin org.codehaus.mojo:clirr-maven-plugin
# These selected modules contain no Plexus components to register.
%pom_remove_plugin org.codehaus.plexus:plexus-component-metadata

for module in doxia-logging-api doxia-sink-api doxia-test-docs; do
    install -Dpm 0644 LICENSE "$module/src/main/resources/META-INF/LICENSE"
    install -Dpm 0644 NOTICE "$module/src/main/resources/META-INF/NOTICE"
done

%check
jar tf doxia-sink-api/target/doxia-sink-api-%{version}.jar > doxia-sink-api/target/jar-contents
grep -Fx 'org/apache/maven/doxia/sink/Sink.class' doxia-sink-api/target/jar-contents
grep -Fx 'org/codehaus/doxia/sink/Sink.class' doxia-sink-api/target/jar-contents
jar tf doxia-test-docs/target/doxia-test-docs-%{version}.jar > doxia-test-docs/target/jar-contents
grep -Fx 'doxia-site/fml/faq.fml' doxia-test-docs/target/jar-contents

%files -f .mfiles
%doc README.md
%license LICENSE NOTICE

%changelog
%autochangelog
