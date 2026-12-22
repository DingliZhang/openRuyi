# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           eclipselink
Version:        5.0.2
Release:        %autorelease
Summary:        EclipseLink persistence provider and MOXy XML and JSON binding
License:        EPL-2.0 OR BSD-3-Clause
URL:            https://eclipse.dev/eclipselink/
VCS:            git:https://github.com/eclipse-ee4j/eclipselink.git
#!RemoteAsset:  sha256:f7a383c018aef7c30ac4b8bb1c3700635830439d7c618f140e3ff12589046d50
Source0:        https://codeload.github.com/eclipse-ee4j/eclipselink/tar.gz/refs/tags/%{version}#/eclipselink-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.sun.istack:istack-commons-runtime:4)
BuildRequires:  mvn(com.sun.istack:istack-commons-tools)
BuildRequires:  mvn(com.sun.xml.bind.external:relaxng-datatype)
BuildRequires:  mvn(com.sun.xml.bind.external:rngom)
BuildRequires:  mvn(com.sun.xml.dtd-parser:dtd-parser)
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api:2)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jakarta.el:jakarta.el-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.cdi-api)
BuildRequires:  mvn(jakarta.enterprise:jakarta.enterprise.lang-model)
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api)
BuildRequires:  mvn(jakarta.interceptor:jakarta.interceptor-api)
BuildRequires:  mvn(jakarta.jms:jakarta.jms-api:3)
BuildRequires:  mvn(jakarta.json:jakarta.json-api)
BuildRequires:  mvn(jakarta.mail:jakarta.mail-api)
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api:3)
BuildRequires:  mvn(jakarta.resource:jakarta.resource-api:2)
BuildRequires:  mvn(jakarta.transaction:jakarta.transaction-api:2)
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api:3)
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api:4)
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api:4)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.eclipse.ee4j:project:pom:2.0.6)
BuildRequires:  mvn(org.glassfish.jaxb:codemodel)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-core)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-runtime:4)
BuildRequires:  mvn(org.glassfish.jaxb:jaxb-xjc)
BuildRequires:  mvn(org.glassfish.jaxb:txw2:4)
BuildRequires:  mvn(org.glassfish.jaxb:xsom)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)
BuildRequires:  mvn(org.postgresql:postgresql)

%description
EclipseLink implements Jakarta Persistence. This package includes the
persistence core, JPQL parser, metamodel processor, JSON and PostgreSQL
extensions and MOXy binding for XML and JSON.

%prep
%autosetup
%pom_xpath_set pom:parent/pom:version 2.0.6 boms/parent
# Neither the Oracle extension nor the test framework is part of these modules.
%pom_remove_dep com.oracle.database.jdbc:ojdbc-bom boms/dependencies
%pom_remove_dep org.junit:junit-bom boms/dependencies
%pom_xpath_set pom:parent/pom:artifactId org.eclipse.persistence.dependencies
%pom_xpath_set pom:parent/pom:relativePath boms/dependencies/pom.xml
# Resolve compatibility APIs by their major version, and ASM by its
# normal unversioned Maven coordinates.
%pom_xpath_set pom:properties/pom:annotation.version 3 boms/dependencies
%pom_xpath_set pom:properties/pom:jpa.api.version 3 boms/dependencies
%pom_xpath_set pom:properties/pom:ws-rs.version 4 boms/dependencies
%pom_xpath_set pom:properties/pom:jaxb.api.version 4 boms/dependencies
%pom_xpath_set pom:properties/pom:asm.version any boms/dependencies

# The release archive timestamp and source revision supply the values
# normally provided by the Maven buildnumber plugin.
stamp=$(date -u -r README.md +%%Y%%m%%d-%%H%%M)
sed -i -e 's/^version=.*/version=%{version}/' \
    -e "s/^qualifier=.*/qualifier=v$stamp/" \
    -e "s/^buildDate=.*/buildDate=${stamp%%-*}/" \
    -e "s/^buildTime=.*/buildTime=${stamp#*-}/" \
    -e 's/^buildRevision=.*/buildRevision=43578dd8d3/' \
    -e 's/^buildType=.*/buildType=RELEASE/' \
    foundation/org.eclipse.persistence.core/src/main/resources/org/eclipse/persistence/version.properties

# MOXy uses classes from the individual JAXB modules rather than the
# combined com.sun.xml.bind distribution.
moxy=moxy/org.eclipse.persistence.moxy
sed -i -e 's/requires static com.sun.tools.xjc;/requires static org.glassfish.jaxb.xjc;\n    requires static com.sun.codemodel;\n    requires static com.sun.xml.xsom;/' \
    -e 's/requires static com.sun.xml.bind.core;/requires static org.glassfish.jaxb.core;/' \
    "$moxy/src/main/java/module-info.java"
%pom_change_dep com.sun.xml.bind:jaxb-xjc org.glassfish.jaxb:jaxb-xjc:any "$moxy"
%pom_change_dep org.eclipse.angus:angus-mail jakarta.mail:jakarta.mail-api:any "$moxy"

# Keep the Jakarta modules separate from the Java EE persistence APIs.
%mvn_compat_version 'org.eclipse.persistence:*' 5 %{version}

%build
# Publish the parent hierarchy required by downstream Maven projects.
for dir in boms/parent boms/bom boms/dependencies .; do
    %mvn_artifact -Dtype=pom "$dir/pom.xml"
done
modules=$(xmvn-resolve -c \
    com.sun.istack:istack-commons-runtime:4 \
    com.sun.istack:istack-commons-tools \
    com.sun.xml.bind.external:relaxng-datatype \
    com.sun.xml.bind.external:rngom \
    com.sun.xml.dtd-parser:dtd-parser \
    jakarta.activation:jakarta.activation-api:2 \
    jakarta.annotation:jakarta.annotation-api:3 \
    jakarta.el:jakarta.el-api \
    jakarta.enterprise:jakarta.enterprise.cdi-api \
    jakarta.enterprise:jakarta.enterprise.lang-model \
    jakarta.inject:jakarta.inject-api \
    jakarta.interceptor:jakarta.interceptor-api \
    jakarta.jms:jakarta.jms-api:3 \
    jakarta.json:jakarta.json-api \
    jakarta.mail:jakarta.mail-api \
    jakarta.persistence:jakarta.persistence-api:3 \
    jakarta.resource:jakarta.resource-api:2 \
    jakarta.transaction:jakarta.transaction-api:2 \
    jakarta.validation:jakarta.validation-api:3 \
    jakarta.ws.rs:jakarta.ws.rs-api:4 \
    jakarta.xml.bind:jakarta.xml.bind-api:4 \
    org.glassfish.jaxb:codemodel \
    org.glassfish.jaxb:jaxb-core \
    org.glassfish.jaxb:jaxb-runtime:4 \
    org.glassfish.jaxb:jaxb-xjc \
    org.glassfish.jaxb:txw2:4 \
    org.glassfish.jaxb:xsom \
    org.ow2.asm:asm \
    org.ow2.asm:asm-commons \
    org.ow2.asm:asm-tree \
    org.postgresql:postgresql)
ant=$(xmvn-resolve -c org.apache.ant:ant)
for dir in jpa/org.eclipse.persistence.jpa.jpql \
           foundation/org.eclipse.persistence.{core,json,pgsql} \
           jpa/org.eclipse.persistence.{jpa,jpa.modelgen} \
           moxy/org.eclipse.persistence.moxy; do
    name=$(basename "$dir")
    opts=()
    if [ "$name" = org.eclipse.persistence.jpa ]; then
        # Ant is a class-path dependency of the optional weaving task.
        opts=(--add-reads org.eclipse.persistence.jpa=ALL-UNNAMED -cp "$ant")
    fi
    mkdir -p "$dir/classes"
    find "$dir/src/main/java" -name '*.java' | sort > "$dir/sources"
    javac -J-Xmx2g -proc:none -encoding UTF-8 --release 17 --module-path "$modules" \
        "${opts[@]}" -d "$dir/classes" @"$dir/sources"
    if test -d "$dir/src/main/resources"; then
        cp -a "$dir/src/main/resources/." "$dir/classes/"
    fi
    jar --create --file "$name.jar" --module-version %{version} -C "$dir/classes" .
    %mvn_artifact "$dir/pom.xml" "$name.jar"
    modules="$modules:$name.jar"
done

%files -f .mfiles
%doc README.md
%license LICENSE.md NOTICE.md

%changelog
%autochangelog
