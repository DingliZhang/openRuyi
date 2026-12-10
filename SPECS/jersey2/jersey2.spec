# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jersey2
Version:        2.46
Release:        %autorelease
Summary:        Jersey 2 REST framework core modules
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://eclipse-ee4j.github.io/jersey/
VCS:            git:https://github.com/eclipse-ee4j/jersey.git
#!RemoteAsset:  sha256:1371cfdcd300a5c014c580ac4e596529a564acb99c1b8de18a405e9bc4c0dbb6
Source0:        %{maven_central_mirror}/org/glassfish/jersey/core/jersey-common/%{version}/jersey-common-%{version}-sources.jar
#!RemoteAsset:  sha256:303153a98db0ce7369a21a6df206da402df14f3e65c86611db1e5f4279ddd005
Source1:        %{maven_central_mirror}/org/glassfish/jersey/core/jersey-client/%{version}/jersey-client-%{version}-sources.jar
#!RemoteAsset:  sha256:f091f97f8727e1f63f0831d5028bea6bc1256045f3c0751c93daba661afb22ef
Source2:        %{maven_central_mirror}/org/glassfish/jersey/core/jersey-server/%{version}/jersey-server-%{version}-sources.jar
#!RemoteAsset:  sha256:0e31a34f2cc741e3d015e444ab3d6849cf416e40408796ea6d7f660b485c3b2d
Source3:        %{maven_central_mirror}/org/glassfish/jersey/containers/jersey-container-servlet-core/%{version}/jersey-container-servlet-core-%{version}-sources.jar
#!RemoteAsset:  sha256:8628b190d626fa6e2810b0fce97c239054fd6c10a8c485106ef1d60195f5eb5f
Source4:        %{maven_central_mirror}/org/glassfish/jersey/containers/jersey-container-servlet/%{version}/jersey-container-servlet-%{version}-sources.jar
#!RemoteAsset:  sha256:3868c15b46fed2e74676ee5a36d0905bf759b2a55dcc8f5b1e15be1a04d41278
Source5:        %{maven_central_mirror}/org/glassfish/jersey/media/jersey-media-jaxb/%{version}/jersey-media-jaxb-%{version}-sources.jar
#!RemoteAsset:  sha256:2533682cbf357806e702805e0f81f2caa6ce645d12c6ccf41d5be9024793ce71
Source6:        %{maven_central_mirror}/org/glassfish/jersey/media/jersey-media-json-jettison/%{version}/jersey-media-json-jettison-%{version}-sources.jar
#!RemoteAsset:  sha256:7aa32089df1e58431ffca86d54d68dab754b407c908bb6db7fd1a23f772a7bb3
Source7:        %{maven_central_mirror}/org/glassfish/jersey/inject/jersey-hk2/%{version}/jersey-hk2-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.ws.rs:jakarta.ws.rs-api) = 2.1.6
BuildRequires:  mvn(jakarta.xml.bind:jakarta.xml.bind-api) = 2.3.3
BuildRequires:  mvn(com.sun.activation:jakarta.activation) = 1.2.2
BuildRequires:  mvn(org.glassfish.hk2.external:jakarta.inject) = 2.6.1
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 1.3.5
BuildRequires:  mvn(jakarta.validation:jakarta.validation-api) = 2.0.2
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 4.0.4
BuildRequires:  mvn(org.osgi:org.osgi.core) = 6.0.0
BuildRequires:  mvn(org.glassfish.hk2:osgi-resource-locator) = 1.0.3
BuildRequires:  mvn(org.codehaus.jettison:jettison) = 1.5.4
BuildRequires:  mvn(org.glassfish.hk2:hk2-api) = 2.6.1
BuildRequires:  mvn(org.glassfish.hk2:hk2-utils) = 2.6.1
BuildRequires:  mvn(org.glassfish.hk2:hk2-locator) = 2.6.1
BuildRequires:  mvn(org.javassist:javassist) = 3.30.2.GA
%description
Jersey 2 common, client, server, and servlet container modules built from
upstream sources. JPA persistence-unit injection is omitted; the remaining
modules are compiled completely, including repackaged ASM and WADL model
sources.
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
install -d jersey-media-jaxb
(cd jersey-media-jaxb && unzip -q %{SOURCE5})
install -d jersey-media-json-jettison
(cd jersey-media-json-jettison && unzip -q %{SOURCE6})
install -d jersey-hk2
(cd jersey-hk2 && unzip -q %{SOURCE7})
cp -p jersey-common/META-INF/LICENSE.md LICENSE
cp -p jersey-common/META-INF/NOTICE.md NOTICE
python3 - <<'PYEOF'
p = 'jersey-common/org/glassfish/jersey/internal/jsr166/SubmissionPublisher.java'
s = open(p).read().replace('    @sun.misc.Contended\n', '')
open(p, 'w').write(s)
PYEOF
python3 - <<'PYEOF'
import os
p = 'jersey-container-servlet-core/org/glassfish/jersey/servlet/internal/PersistenceUnitBinder.java'
if os.path.exists(p):
    os.unlink(p)
p = 'jersey-container-servlet-core/org/glassfish/jersey/servlet/WebComponent.java'
s = open(p).read()
s = s.replace('import org.glassfish.jersey.servlet.internal.PersistenceUnitBinder;\n', '')
old = '''                // @PersistenceUnit
                final Enumeration initParams = servletConfig.getInitParameterNames();
                while (initParams.hasMoreElements()) {
                    final String initParamName = (String) initParams.nextElement();

                    if (initParamName.startsWith(PersistenceUnitBinder.PERSISTENCE_UNIT_PREFIX)) {
                        install(new PersistenceUnitBinder(servletConfig));
                        break;
                    }
                }
'''
s = s.replace(old, '')
open(p, 'w').write(s)

version = '2.46'
def dep(group, artifact, depver=None, scope=None):
    return (group, artifact, depver or version, scope)
deps = {
'jersey-common': [dep('jakarta.ws.rs','jakarta.ws.rs-api','2.1.6'),dep('jakarta.annotation','jakarta.annotation-api','1.3.5'),dep('org.glassfish.hk2.external','jakarta.inject','2.6.1'),dep('com.sun.activation','jakarta.activation','1.2.2','provided'),dep('org.osgi','org.osgi.core','6.0.0','provided'),dep('org.glassfish.hk2','osgi-resource-locator','1.0.3')],
'jersey-client': [dep('org.glassfish.jersey.core','jersey-common'),dep('jakarta.ws.rs','jakarta.ws.rs-api','2.1.6'),dep('org.glassfish.hk2.external','jakarta.inject','2.6.1')],
'jersey-server': [dep('org.glassfish.jersey.core','jersey-common'),dep('org.glassfish.jersey.core','jersey-client'),dep('jakarta.ws.rs','jakarta.ws.rs-api','2.1.6'),dep('jakarta.xml.bind','jakarta.xml.bind-api','2.3.3','provided'),dep('jakarta.validation','jakarta.validation-api','2.0.2'),dep('org.glassfish.hk2.external','jakarta.inject','2.6.1')],
'jersey-container-servlet-core': [dep('org.glassfish.jersey.core','jersey-server'),dep('jakarta.servlet','jakarta.servlet-api','4.0.4','provided'),dep('org.glassfish.hk2.external','jakarta.inject','2.6.1')],
'jersey-container-servlet': [dep('org.glassfish.jersey.containers','jersey-container-servlet-core'),dep('jakarta.servlet','jakarta.servlet-api','4.0.4','provided')],
'jersey-media-jaxb': [dep('org.glassfish.jersey.core','jersey-common'),dep('jakarta.ws.rs','jakarta.ws.rs-api','2.1.6'),dep('org.glassfish.hk2.external','jakarta.inject','2.6.1'),dep('jakarta.xml.bind','jakarta.xml.bind-api','2.3.3','provided')],
'jersey-media-json-jettison': [dep('org.glassfish.jersey.core','jersey-common'),dep('org.glassfish.jersey.media','jersey-media-jaxb'),dep('org.codehaus.jettison','jettison','1.5.4'),dep('jakarta.xml.bind','jakarta.xml.bind-api','2.3.3','provided')],
'jersey-hk2': [dep('org.glassfish.jersey.core','jersey-common'),dep('org.glassfish.hk2','hk2-locator','2.6.1'),dep('org.javassist','javassist','3.30.2-GA')],
}
groups = {'jersey-common':'org.glassfish.jersey.core','jersey-client':'org.glassfish.jersey.core','jersey-server':'org.glassfish.jersey.core','jersey-container-servlet-core':'org.glassfish.jersey.containers','jersey-container-servlet':'org.glassfish.jersey.containers','jersey-media-jaxb':'org.glassfish.jersey.media','jersey-media-json-jettison':'org.glassfish.jersey.media','jersey-hk2':'org.glassfish.jersey.inject'}
for artifact, dependencies in deps.items():
    lines = ['<project xmlns="http://maven.apache.org/POM/4.0.0">','  <modelVersion>4.0.0</modelVersion>','  <groupId>'+groups[artifact]+'</groupId>','  <artifactId>'+artifact+'</artifactId>','  <version>'+version+'</version>','  <packaging>jar</packaging>','  <dependencies>']
    for group, departifact, depver, scope in dependencies:
        lines += ['    <dependency>','      <groupId>'+group+'</groupId>','      <artifactId>'+departifact+'</artifactId>','      <version>'+depver+'</version>']
        if scope:
            lines.append('      <scope>'+scope+'</scope>')
        lines.append('    </dependency>')
    lines += ['  </dependencies>','</project>']
    open(artifact + '.pom', 'w').write('\n'.join(lines) + '\n')
PYEOF
%build
wsrs=$(xmvn-resolve jakarta.ws.rs:jakarta.ws.rs-api:2.1.6)
jaxb=$(xmvn-resolve jakarta.xml.bind:jakarta.xml.bind-api:2.3.3)
activation=$(xmvn-resolve com.sun.activation:jakarta.activation:1.2.2)
inject=$(xmvn-resolve org.glassfish.hk2.external:jakarta.inject:2.6.1)
annotation=$(xmvn-resolve jakarta.annotation:jakarta.annotation-api:1.3.5)
validation=$(xmvn-resolve jakarta.validation:jakarta.validation-api:2.0.2)
servlet=$(xmvn-resolve jakarta.servlet:jakarta.servlet-api:4.0.4)
osgi=$(xmvn-resolve org.osgi:org.osgi.core:6.0.0)
locator=$(xmvn-resolve org.glassfish.hk2:osgi-resource-locator:1.0.3)
jettison=$(xmvn-resolve org.codehaus.jettison:jettison:1.5.4)
hk2api=$(xmvn-resolve org.glassfish.hk2:hk2-api:2.6.1)
hk2utils=$(xmvn-resolve org.glassfish.hk2:hk2-utils:2.6.1)
hk2locator=$(xmvn-resolve org.glassfish.hk2:hk2-locator:2.6.1)
javassist=$(xmvn-resolve org.javassist:javassist:3.30.2-GA)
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
compile_one jersey-media-jaxb target/jersey-common.jar:"$wsrs:$annotation:$inject:$jaxb:$osgi:$locator"
compile_one jersey-media-json-jettison target/jersey-common.jar:target/jersey-media-jaxb.jar:"$wsrs:$annotation:$inject:$jaxb:$jettison"
compile_one jersey-hk2 target/jersey-common.jar:"$wsrs:$annotation:$inject:$hk2api:$hk2utils:$hk2locator:$javassist"
compile_one jersey-client target/jersey-common.jar:"$wsrs:$annotation:$inject"
compile_one jersey-server target/jersey-common.jar:target/jersey-client.jar:"$wsrs:$annotation:$inject:$jaxb:$validation:$osgi:$locator"
compile_one jersey-container-servlet-core target/jersey-common.jar:target/jersey-client.jar:target/jersey-server.jar:"$wsrs:$annotation:$inject:$servlet"
compile_one jersey-container-servlet target/jersey-common.jar:target/jersey-client.jar:target/jersey-server.jar:target/jersey-container-servlet-core.jar:"$wsrs:$servlet"
for module in jersey-common jersey-media-jaxb jersey-media-json-jettison jersey-hk2 jersey-client jersey-server jersey-container-servlet-core jersey-container-servlet; do
    %mvn_artifact "$module.pom" "target/$module.jar"
done
%install
%mvn_install
%check
jar tf target/jersey-common.jar | grep -Fx 'META-INF/services/org.glassfish.jersey.internal.spi.AutoDiscoverable'
jar tf target/jersey-server.jar | grep -Fx 'META-INF/services/javax.ws.rs.ext.RuntimeDelegate'
jar tf target/jersey-server.jar | grep -Fx 'org/glassfish/jersey/server/ResourceConfig.class'
jar tf target/jersey-media-jaxb.jar | grep -Fx 'org/glassfish/jersey/jaxb/internal/XmlRootElementJaxbProvider.class'
jar tf target/jersey-media-json-jettison.jar | grep -Fx 'org/glassfish/jersey/jettison/JettisonFeature.class'
jar tf target/jersey-container-servlet-core.jar | grep -Fx 'org/glassfish/jersey/servlet/ServletContainer.class'
jar tf target/jersey-hk2.jar | grep -Fx 'META-INF/services/org.glassfish.jersey.internal.inject.InjectionManagerFactory'
jar tf target/jersey-container-servlet.jar | grep -Fx 'org/glassfish/jersey/servlet/init/JerseyServletContainerInitializer.class'
%files -f .mfiles
%license LICENSE NOTICE
%changelog
%autochangelog
