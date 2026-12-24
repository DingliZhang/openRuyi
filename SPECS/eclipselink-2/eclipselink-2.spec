# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           eclipselink-2
Version:        2.7.16
Release:        %autorelease
Summary:        EclipseLink persistence core and MOXy XML and JSON binding
License:        EPL-2.0 OR BSD-3-Clause
URL:            https://eclipse.dev/eclipselink/
VCS:            git:https://github.com/eclipse-ee4j/eclipselink.git
#!RemoteAsset:  sha256:a49a9231156cd45af2812864a563398dc53016f5aa8e3910a3c211147cd76882
Source0:        https://codeload.github.com/eclipse-ee4j/eclipselink/tar.gz/refs/tags/%{version}#/eclipselink-%{version}.tar.gz
#!RemoteAsset:  sha256:307b9ecf2e269c4e53acc8b51ba49b11c71d83942ec770b01436056d3f63bcfd
Source1:       https://codeload.github.com/eclipse-ee4j/eclipselink-asm/tar.gz/refs/tags/9.8.0#/eclipselink-asm-9.8.0.tar.gz
#!RemoteAsset:  sha256:73fb12104df4367108e236db4a344347587b46767d6605a833ad7214ecb800a6
Source2:       https://maven.aliyun.com/repository/central/org/eclipse/persistence/org.eclipse.persistence.core/%{version}/org.eclipse.persistence.core-%{version}.pom
#!RemoteAsset:  sha256:811021bd2182d2cec77476af3a63c7f347c9464f027d2075e050a74c2dd278a8
Source3:       https://maven.aliyun.com/repository/central/org/eclipse/persistence/org.eclipse.persistence.moxy/%{version}/org.eclipse.persistence.moxy-%{version}.pom
#!RemoteAsset:  sha256:3263f85c7994777937e6290b7a0c875ba4da20250d5caf49c0b61cf2e9b1a0a2
Source4:       https://maven.aliyun.com/repository/central/org/eclipse/persistence/org.eclipse.persistence.jpa.jpql/%{version}/org.eclipse.persistence.jpa.jpql-%{version}.pom
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api:2)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api)
BuildRequires:  mvn(jakarta.resource:jakarta.resource-api)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires:  mvn(javax.json:javax.json-api)
BuildRequires:  mvn(javax.mail:javax.mail-api)
BuildRequires:  mvn(javax.validation:validation-api)
BuildRequires:  mvn(org.antlr:antlr-runtime)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
EclipseLink Core provides the mapping, persistence and query services
used by MOXy. MOXy implements the Java XML Binding API and supports
mapping objects to both XML and JSON.

%prep
%setup -q -n eclipselink-%{version} -a 1
jpql=jpa/org.eclipse.persistence.jpa.jpql
core=foundation/org.eclipse.persistence.core
moxy=moxy/org.eclipse.persistence.moxy
cp -p %{SOURCE4} "$jpql/pom.xml"
cp -p %{SOURCE2} "$core/pom.xml"
cp -p %{SOURCE3} "$moxy/pom.xml"

# Use the distribution ASM and ANTLR runtimes. Only the class writer is
# specific to EclipseLink. Keep it in the core helper package.
writer=org/eclipse/persistence/internal/helper/EclipseLinkASMClassWriter.java
cp eclipselink-asm-9.8.0/org.eclipse.persistence.asm/src/main/java/org/eclipse/persistence/internal/libraries/asm/EclipseLinkASMClassWriter.java "$core/src/$writer"
sed -i '/^package /cpackage org.eclipse.persistence.internal.helper;\nimport org.objectweb.asm.ClassWriter;\nimport org.objectweb.asm.Opcodes;' "$core/src/$writer"
find "$core/src" "$moxy/src" -name '*.java' -print0 | xargs -0 sed -i \
    -e 's/org\.eclipse\.persistence\.internal\.libraries\.asm\.EclipseLinkASMClassWriter/org.eclipse.persistence.internal.helper.EclipseLinkASMClassWriter/g' \
    -e 's/org\.eclipse\.persistence\.internal\.libraries\.asm\./org.objectweb.asm./g' \
    -e 's/org\.eclipse\.persistence\.internal\.libraries\.antlr\./org.antlr./g'
%pom_change_dep :org.eclipse.persistence.asm org.ow2.asm:asm:any "$core"
%pom_add_dep org.eclipse.persistence:org.eclipse.persistence.jpa.jpql:%{version} "$core"
%pom_add_dep org.antlr:antlr-runtime "$core"
%pom_add_dep javax.json:javax.json-api "$core"
%pom_add_dep jakarta.xml.bind:jakarta.xml.bind-api "$moxy"
%pom_add_dep javax.validation:validation-api "$moxy"

# The mapper returns DescriptorException or RuntimeException. Give javac
# its common unchecked exception type when inferring the method reference.
sed -i 's/return PrivilegedAccessHelper\.callDoPrivilegedWithException(/return PrivilegedAccessHelper.<Object, RuntimeException>callDoPrivilegedWithException(/' \
    "$moxy/src/org/eclipse/persistence/internal/jaxb/MultiArgInstantiationPolicy.java"

# Use the release archive timestamp and revision for the upstream version template.
stamp=$(date -u -r README.md +%%Y%%m%%d-%%H%%M)
sed -i -e 's/@VERSION@/%{version}/g' -e "s/@QUALIFIER@/v$stamp/g" \
    -e "s/@BUILD_DATE@/${stamp%%-*}/g" -e "s/@BUILD_TIME@/${stamp#*-}/g" \
    -e 's/@BUILD_REVISION@/47773a333b/g' -e 's/@BUILD_TYPE@/RELEASE/g' \
    "$core/src/org/eclipse/persistence/Version.java"
sed -i '/^Require-Bundle: org.eclipse.persistence.antlr;/d' "$core/META-INF/MANIFEST.MF"
sed -i '/^Require-Bundle: /s/,$//' "$moxy/META-INF/MANIFEST.MF"
sed -i -e '/^ org.eclipse.persistence.asm;/d' -e '/^Created-By:/d' \
    -e 's/^Bundle-Version: .*/Bundle-Version: %{version}/' \
    -e 's/org\.eclipse\.persistence\.internal\.libraries\.antlr\./org.antlr./g' \
    -e 's/org\.eclipse\.persistence\.internal\.libraries\.asm;/org.objectweb.asm;/' \
    -e '/com.sun.codemodel;\|com.sun.tools.xjc/s/;version="\[2.2.11,3)"//' \
    "$jpql/META-INF/MANIFEST.MF" "$core/META-INF/MANIFEST.MF" "$moxy/META-INF/MANIFEST.MF"

%build
jpql=jpa/org.eclipse.persistence.jpa.jpql
core=foundation/org.eclipse.persistence.core
moxy=moxy/org.eclipse.persistence.moxy
cp=$(xmvn-resolve -c jakarta.activation:jakarta.activation-api jakarta.enterprise:jakarta.enterprise.cdi-api:2 \
    jakarta.jms:jakarta.jms-api jakarta.persistence:jakarta.persistence-api \
    jakarta.resource:jakarta.resource-api jakarta.transaction:jakarta.transaction-api \
    jakarta.ws.rs:jakarta.ws.rs-api jakarta.xml.bind:jakarta.xml.bind-api \
    javax.json:javax.json-api javax.mail:javax.mail-api \
    javax.validation:validation-api org.antlr:antlr-runtime \
    org.glassfish.jaxb:codemodel org.glassfish.jaxb:jaxb-core \
    org.glassfish.jaxb:jaxb-runtime org.glassfish.jaxb:jaxb-xjc \
    org.glassfish.jaxb:xsom org.ow2.asm:asm)
for module in "$jpql" "$core" "$moxy"; do
    name=$(basename "$module")
    mkdir -p "$module/classes"
    find "$module/src" -name '*.java' | sort > "$module/sources"
    javac -J-Xmx2g -proc:none -encoding UTF-8 --release 8 -cp "$cp" \
        -d "$module/classes" @"$module/sources"
    jar cfm "$name.jar" "$module/META-INF/MANIFEST.MF" -C "$module/classes" . -C "$module/resource" .
    %mvn_artifact "$module/pom.xml" "$name.jar"
    cp="$name.jar:$cp"
done

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
