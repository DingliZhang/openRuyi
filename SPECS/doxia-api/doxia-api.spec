# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           doxia-api
Version:        1.11.1
Release:        %autorelease
Summary:        Apache Doxia document and logging APIs
License:        Apache-2.0
URL:            https://maven.apache.org/doxia/
VCS:            git:https://github.com/apache/maven-doxia.git
#!RemoteAsset:  sha256:642f5646ff2cb9d7a9ca1f20897e6db96e6fc7985b0dfa7731e10b7126503c36
Source0:        https://archive.apache.org/dist/maven/doxia/doxia-%{version}-source-release.zip
BuildArch:      noarch

BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.codehaus.plexus:plexus-container-default)

Requires:       mvn(org.codehaus.plexus:plexus-container-default)

%description
The Doxia Sink and Logging APIs allow Maven reporting tools to process
documents through a common event interface.

%prep
%autosetup -n doxia-%{version}
for module in doxia-logging-api doxia-sink-api; do
    %pom_remove_parent "$module"
    %pom_xpath_inject "pom:project" "<groupId>org.apache.maven.doxia</groupId>" "$module"
    %pom_xpath_inject "pom:project" "<version>%{version}</version>" "$module"
done
%pom_change_dep :doxia-logging-api org.apache.maven.doxia:doxia-logging-api:%{version} doxia-sink-api
%pom_change_dep :plexus-container-default org.codehaus.plexus:plexus-container-default:2.1.0 doxia-logging-api

%build
compile_path="$(xmvn-resolve org.codehaus.plexus:plexus-container-default)"
for module in doxia-logging-api doxia-sink-api; do
    install -d "$module/target/classes/META-INF"
    find "$module/src/main/java" -name '*.java' -print | LC_ALL=C sort > "$module/target/sources"
    javac --release 8 -encoding UTF-8 -cp "$compile_path" \
        -d "$module/target/classes" @"$module/target/sources"
    install -pm 0644 LICENSE NOTICE "$module/target/classes/META-INF/"
    jar --create --file "$module/target/$module.jar" -C "$module/target/classes" .
    %mvn_artifact "$module/pom.xml" "$module/target/$module.jar"
    compile_path="$compile_path:$module/target/$module.jar"
done

%install
%mvn_install

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
