# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           bcpkix-jdk18on
Version:        1.82
Release:        %autorelease
Summary:        Bouncy Castle PKIX and utility APIs
License:        MIT
URL:            https://www.bouncycastle.org/
#!RemoteAsset:  sha256:2eb514947cc1543195af2242681c59f3fced439f1649a63fca83053e07d3e250
Source0:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcutil-jdk18on/%{version}/bcutil-jdk18on-%{version}-sources.jar
#!RemoteAsset:  sha256:feb130d8393485cb5a829c83e0b056c18da3bbe6a9824b707d92302ffff8c2bf
Source1:        https://maven.aliyun.com/repository/central/org/bouncycastle/bcpkix-jdk18on/%{version}/bcpkix-jdk18on-%{version}-sources.jar
Source2:        LICENSE
Source3:        bcutil-jdk18on.pom
Source4:        bcpkix-jdk18on.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on) = %{version}

%description
Bouncy Castle PKIX, certificate, CMS, and utility APIs built from upstream Java sources for the offline
Maven package repository.

%prep
%autosetup -c -T
install -d util pkix
(cd util && unzip -qq %{SOURCE0})
(cd pkix && unzip -qq %{SOURCE1})
cp -p %{SOURCE2} LICENSE

%build
bcprov="$(xmvn-resolve org.bouncycastle:bcprov-jdk18on)"

compile_module() {
    module="$1"
    artifact="$2"
    cp="$3"
    install -d "$module/classes"
    (cd "$module" && find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > sources.tmp)
    sed "s|^|$module/|" "$module/sources.tmp" > "$module/sources"
    javac --release 8 -encoding UTF-8 -cp "$cp" -d "$module/classes" @"$module/sources"
    (cd "$module" && find . -path './classes' -prune -o -type f ! -name '*.java' ! -name 'sources*' \
        ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -print0 | tar --null -cf - -T -) | \
        (cd "$module/classes" && tar xf -)
    jar --create --file "target-$artifact.jar" -C "$module/classes" .
}

compile_module util bcutil-jdk18on "$bcprov"
compile_module pkix bcpkix-jdk18on "$bcprov:target-bcutil-jdk18on.jar"
%mvn_artifact %{SOURCE3} target-bcutil-jdk18on.jar
%mvn_artifact %{SOURCE4} target-bcpkix-jdk18on.jar

%install
%mvn_install

%check
jar tf target-bcutil-jdk18on.jar | grep -Fx 'org/bouncycastle/asn1/bsi/BSIObjectIdentifiers.class'
jar tf target-bcpkix-jdk18on.jar | grep -Fx 'org/bouncycastle/cert/X509v3CertificateBuilder.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
