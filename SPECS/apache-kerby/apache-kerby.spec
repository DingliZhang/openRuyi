# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           apache-kerby
Version:        2.0.3
Release:        %autorelease
Summary:        Apache Kerby Kerberos libraries
License:        Apache-2.0
URL:            https://directory.apache.org/kerby/
VCS:            git:https://github.com/apache/directory-kerby.git
#!RemoteAsset:  sha256:fcef7b00a440187a424bcf23139f7eaae52a56c38c9208dcc81b578210a7304f
Source0:        %{maven_central_mirror}/org/apache/kerby/kerby-asn1/%{version}/kerby-asn1-%{version}-sources.jar
Source1:        kerby-asn1.pom
#!RemoteAsset:  sha256:9bcdfc179fdd7815681113fbd8e25e3ee4d54c9dd5f30ea35076fecadc4f72fe
Source2:        %{maven_central_mirror}/org/apache/kerby/kerby-util/%{version}/kerby-util-%{version}-sources.jar
Source3:        kerby-util.pom
#!RemoteAsset:  sha256:4e89af457cbd1427cd6d07f92cc1159654ae8f33de62bf15bff94326cfa517c0
Source4:        %{maven_central_mirror}/org/apache/kerby/kerby-config/%{version}/kerby-config-%{version}-sources.jar
Source5:        kerby-config.pom
#!RemoteAsset:  sha256:d64a0fc24fa6974a433e8ea60a7913574ee54944283da040a9106a364fd668b7
Source6:        %{maven_central_mirror}/org/apache/kerby/kerby-pkix/%{version}/kerby-pkix-%{version}-sources.jar
Source7:        kerby-pkix.pom
#!RemoteAsset:  sha256:78c1f836ae2f90c0ce91b9ed93e6e2c4cbbf54ba4ef6a8974ca5d99685c4d5a7
Source8:        %{maven_central_mirror}/org/apache/kerby/kerb-core/%{version}/kerb-core-%{version}-sources.jar
Source9:        kerb-core.pom
#!RemoteAsset:  sha256:6a4e9a5ed1fab268fa4d31613e35ed5d0030c7c5774870c5d1086d78cabf307b
Source10:       %{maven_central_mirror}/org/apache/kerby/kerb-crypto/%{version}/kerb-crypto-%{version}-sources.jar
Source11:       kerb-crypto.pom
#!RemoteAsset:  sha256:6b1272940f964f38ec9b952bd5151d0e5d14725213384f9a51289dfd9dea865a
Source12:       %{maven_central_mirror}/org/apache/kerby/kerb-util/%{version}/kerb-util-%{version}-sources.jar
Source13:       kerb-util.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.slf4j:slf4j-api)

%description
Apache Kerby is a Java Kerberos implementation. This package builds the core
ASN.1, utility, configuration, PKIX, cryptographic, and Kerberos type modules
needed by Hadoop authentication.

%prep
%autosetup -c -T
for module in kerby-asn1 kerby-util kerby-config kerby-pkix kerb-core kerb-crypto kerb-util; do
    install -d "$module"
done
unzip -q %{SOURCE0} -d kerby-asn1
unzip -q %{SOURCE2} -d kerby-util
unzip -q %{SOURCE4} -d kerby-config
unzip -q %{SOURCE6} -d kerby-pkix
unzip -q %{SOURCE8} -d kerb-core
unzip -q %{SOURCE10} -d kerb-crypto
unzip -q %{SOURCE12} -d kerb-util
cp -p kerb-core/META-INF/LICENSE LICENSE
cp -p kerb-core/META-INF/NOTICE NOTICE

%build
build_module() {
    module="$1"
    shift
    install -d "$module/classes"
    find "$module/org" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 8 -encoding UTF-8 "$@" -d "$module/classes" @"$module/sources"
    jar --create --file "target/$module.jar" -C "$module/classes" .
}
install -d target
slf4j=$(xmvn-resolve org.slf4j:slf4j-api)
build_module kerby-asn1
build_module kerby-util
build_module kerby-config -cp "$slf4j"
build_module kerby-pkix -cp "target/kerby-asn1.jar:target/kerby-util.jar:$slf4j"
build_module kerb-core -cp "target/kerby-asn1.jar:target/kerby-util.jar:target/kerby-pkix.jar:$slf4j"
build_module kerb-crypto -cp "target/kerby-asn1.jar:target/kerby-util.jar:target/kerby-pkix.jar:target/kerb-core.jar:$slf4j"
build_module kerb-util -cp "target/kerby-asn1.jar:target/kerby-util.jar:target/kerby-config.jar:target/kerby-pkix.jar:target/kerb-core.jar:target/kerb-crypto.jar:$slf4j"
%mvn_artifact %{SOURCE1} target/kerby-asn1.jar
%mvn_artifact %{SOURCE3} target/kerby-util.jar
%mvn_artifact %{SOURCE5} target/kerby-config.jar
%mvn_artifact %{SOURCE7} target/kerby-pkix.jar
%mvn_artifact %{SOURCE9} target/kerb-core.jar
%mvn_artifact %{SOURCE11} target/kerb-crypto.jar
%mvn_artifact %{SOURCE13} target/kerb-util.jar

%install
%mvn_install

%check
jar tf target/kerb-core.jar | grep -Fx 'org/apache/kerby/kerberos/kerb/KrbException.class'
jar tf target/kerb-util.jar | grep -Fx 'org/apache/kerby/kerberos/kerb/util/EncryptionUtil.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
