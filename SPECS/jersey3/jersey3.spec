# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jersey3
Version:        3.0.18
Release:        %autorelease
Summary:        Jersey 3 REST framework core modules
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://eclipse-ee4j.github.io/jersey/
VCS:            git:https://github.com/eclipse-ee4j/jersey.git
#!RemoteAsset:  sha256:2fcac8306926e15ba1e1f3bbbec101fa73b764392cc7eb2087f077d092b35b72
Source0:        %{maven_central_mirror}/org/glassfish/jersey/core/jersey-common/%{version}/jersey-common-%{version}-sources.jar
#!RemoteAsset:  sha256:e062d54ded723572fc1697ec6bfa17470a5914459a6411d21fb514b53f2342f9
Source1:        %{maven_central_mirror}/org/glassfish/jersey/core/jersey-client/%{version}/jersey-client-%{version}-sources.jar
#!RemoteAsset:  sha256:4ba2f18659dc6e707326e91d4e8e47717b07bcfc5a2323c40636be2163fdd14c
Source2:        %{maven_central_mirror}/org/glassfish/jersey/core/jersey-server/%{version}/jersey-server-%{version}-sources.jar
#!RemoteAsset:  sha256:ace3cc089b7e7017aded8ba59225b63ba83202d7bb683bdac52e61287e484076
Source3:        %{maven_central_mirror}/org/glassfish/jersey/containers/jersey-container-servlet-core/%{version}/jersey-container-servlet-core-%{version}-sources.jar
#!RemoteAsset:  sha256:429ae400a4c283defae9d5052deb4df7060b0e545eabb1511af3fdd898e63466
Source4:        %{maven_central_mirror}/org/glassfish/jersey/containers/jersey-container-servlet/%{version}/jersey-container-servlet-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 3.0.0
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 4.0.2
BuildRequires:  mvn(jakarta.activation:jakarta.activation-api) = 2.1.3
BuildRequires:  mvn(jakarta.inject:jakarta.inject-api) = 2.0.1
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 2.1.1
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api) = 3.0.2
BuildRequires:  mvn(jakarta.persistence:jakarta.persistence-api) = 3.1.0
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 5.0.0
BuildRequires:  mvn(org.osgi:org.osgi.core) = 6.0.0
BuildRequires:  mvn(org.glassfish.hk2:osgi-resource-locator) = 1.0.3
%description
Jersey 3 common, client, server, and servlet container modules built from
upstream sources. The HK2 injection implementation is intentionally not part
of this package; the modules themselves are compiled completely, including the
repackaged ASM and WADL model sources.
%prep
%autosetup -c -T
install -d jersey-common
(cd jersey-common && unzip -q %{SOURCE0})
install -d jersey-client
(cd jersey-client && unzip -q %{SOURCE1})
install -d jersey-server
(cd jersey-server && unzip -q %{SOURCE2})
install -d jersey-container-servlet-core
(cd jersey-container-servlet-core && unzip -q %{SOURCE3})
install -d jersey-container-servlet
(cd jersey-container-servlet && unzip -q %{SOURCE4})
cp -p jersey-common/META-INF/LICENSE.md LICENSE
cp -p jersey-common/META-INF/NOTICE.md NOTICE
python3 - <<'PYEOF'
p = 'jersey-common/org/glassfish/jersey/internal/jsr166/SubmissionPublisher.java'
s = open(p).read().replace('    @sun.misc.Contended\n', '')
open(p, 'w').write(s)
PYEOF
python3 - <<'PYEOF'
version = '3.0.18'
def dep(group, artifact, depver=None):
    return (group, artifact, depver or version)
deps = {
'jersey-common': [dep('jakarta.ws.rs','jakarta.ws.rs-api','3.0.0'),dep('jakarta.annotation','jakarta.annotation-api','2.1.1'),dep('jakarta.inject','jakarta.inject-api','2.0.1'),dep('jakarta.activation','jakarta.activation-api','2.1.3'),dep('org.osgi','org.osgi.core','6.0.0'),dep('org.glassfish.hk2','osgi-resource-locator','1.0.3')],
'jersey-client': [dep('org.glassfish.jersey.core','jersey-common'),dep('jakarta.ws.rs','jakarta.ws.rs-api','3.0.0'),dep('jakarta.inject','jakarta.inject-api','2.0.1')],
'jersey-server': [dep('org.glassfish.jersey.core','jersey-common'),dep('org.glassfish.jersey.core','jersey-client'),dep('jakarta.ws.rs','jakarta.ws.rs-api','3.0.0'),dep('jakarta.xml.bind','jakarta.xml.bind-api','4.0.2'),dep('jakarta.validation','jakarta.validation-api','3.0.2'),dep('jakarta.inject','jakarta.inject-api','2.0.1')],
'jersey-container-servlet-core': [dep('org.glassfish.jersey.core','jersey-server'),dep('jakarta.servlet','jakarta.servlet-api','5.0.0'),dep('jakarta.persistence','jakarta.persistence-api','3.1.0')],
'jersey-container-servlet': [dep('org.glassfish.jersey.containers','jersey-container-servlet-core'),dep('jakarta.servlet','jakarta.servlet-api','5.0.0')],
}
groups = {'jersey-common':'org.glassfish.jersey.core','jersey-client':'org.glassfish.jersey.core','jersey-server':'org.glassfish.jersey.core','jersey-container-servlet-core':'org.glassfish.jersey.containers','jersey-container-servlet':'org.glassfish.jersey.containers'}
for artifact, dependencies in deps.items():
    lines = ['<project xmlns="http://maven.apache.org/POM/4.0.0">','  <modelVersion>4.0.0</modelVersion>','  <groupId>'+groups[artifact]+'</groupId>','  <artifactId>'+artifact+'</artifactId>','  <version>'+version+'</version>','  <packaging>jar</packaging>','  <dependencies>']
    for group, departifact, depver in dependencies:
        lines += ['    <dependency>','      <groupId>'+group+'</groupId>','      <artifactId>'+departifact+'</artifactId>','      <version>'+depver+'</version>','    </dependency>']
    lines += ['  </dependencies>','</project>']
    open(artifact + '.pom', 'w').write('\n'.join(lines) + '\n')
PYEOF
%build
wsrs=$(xmvn-resolve jakarta.ws.rs:jakarta.ws.rs-api:3.0.0)
jaxb=$(xmvn-resolve jakarta.xml.bind:jakarta.xml.bind-api:4.0.2)
activation=$(xmvn-resolve jakarta.activation:jakarta.activation-api:2.1.3)
inject=$(xmvn-resolve jakarta.inject:jakarta.inject-api:2.0.1)
annotation=$(xmvn-resolve jakarta.annotation:jakarta.annotation-api:2.1.1)
validation=$(xmvn-resolve jakarta.validation:jakarta.validation-api:3.0.2)
persistence=$(xmvn-resolve jakarta.persistence:jakarta.persistence-api:3.1.0)
servlet=$(xmvn-resolve jakarta.servlet:jakarta.servlet-api:5.0.0)
osgi=$(xmvn-resolve org.osgi:org.osgi.core:6.0.0)
locator=$(xmvn-resolve org.glassfish.hk2:osgi-resource-locator:1.0.3)
compile_one() {
    module="$1"
    shift
    install -d "target/$module-classes"
    find "$module" -type f -name '*.java' ! -name module-info.java ! -path '*/META-INF/versions/*' -print | LC_ALL=C sort > "target/$module-sources"
    javac --release 11 -encoding UTF-8 -cp "$*" -d "target/$module-classes" @"target/$module-sources"
    (cd "$module" && find . -type f ! -name '*.java' -print0 | tar --null -cf - -T - | tar -xf - -C "../target/$module-classes")
    jar --create --file "target/$module.jar" -C "target/$module-classes" .
}
install -d target
compile_one jersey-common "$wsrs:$annotation:$inject:$activation:$osgi:$locator"
compile_one jersey-client target/jersey-common.jar:"$wsrs:$annotation:$inject"
compile_one jersey-server target/jersey-common.jar:target/jersey-client.jar:"$wsrs:$annotation:$inject:$jaxb:$validation:$osgi:$locator"
compile_one jersey-container-servlet-core target/jersey-common.jar:target/jersey-client.jar:target/jersey-server.jar:"$wsrs:$annotation:$inject:$servlet:$persistence"
compile_one jersey-container-servlet target/jersey-common.jar:target/jersey-client.jar:target/jersey-server.jar:target/jersey-container-servlet-core.jar:"$wsrs:$servlet"
for module in jersey-common jersey-client jersey-server jersey-container-servlet-core jersey-container-servlet; do
    %mvn_artifact "$module.pom" "target/$module.jar"
done
%install
%mvn_install
%check
jar tf target/jersey-common.jar | grep -Fx 'META-INF/services/jakarta.ws.rs.ext.RuntimeDelegate'
jar tf target/jersey-server.jar | grep -Fx 'org/glassfish/jersey/server/ResourceConfig.class'
jar tf target/jersey-container-servlet-core.jar | grep -Fx 'org/glassfish/jersey/servlet/ServletContainer.class'
jar tf target/jersey-container-servlet.jar | grep -Fx 'org/glassfish/jersey/servlet/init/JerseyServletContainerInitializer.class'
%files -f .mfiles
%license LICENSE NOTICE
%changelog
%autochangelog
