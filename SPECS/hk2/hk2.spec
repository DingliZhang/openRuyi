# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           hk2
Version:        2.6.1
Release:        %autorelease
Summary:        HK2 dependency injection framework
License:        EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0
URL:            https://javaee.github.io/hk2/
VCS:            git:https://github.com/eclipse-ee4j/glassfish-hk2.git
#!RemoteAsset:  sha256:13392e5ad2540a5718abb1dc7c380ebd754c1b95c7d6140dd38bfeade1e6dd21
Source0:        %{maven_central_mirror}/org/glassfish/hk2/external/aopalliance-repackaged/%{version}/aopalliance-repackaged-%{version}-sources.jar
#!RemoteAsset:  sha256:636e56f6454a7c680271dd8e2e49d1fd50625bb9e206555a14ccf900188cc18c
Source1:        %{maven_central_mirror}/org/glassfish/hk2/hk2-api/%{version}/hk2-api-%{version}-sources.jar
#!RemoteAsset:  sha256:36552a965412a1d5a9eb2ee0282fd224151e79ac5dc42ae794f0bac67e523dc5
Source2:        %{maven_central_mirror}/org/glassfish/hk2/hk2-utils/%{version}/hk2-utils-%{version}-sources.jar
#!RemoteAsset:  sha256:d76811aeabe487e35001fb4a0ab3d986a091c331f4d61962c33f6c98f94e5053
Source3:        %{maven_central_mirror}/org/glassfish/hk2/hk2-locator/%{version}/hk2-locator-%{version}-sources.jar
#!RemoteAsset:  sha256:603d0e07134189505c76a8c8d5d4451a91bf1327a05f1f5bcea09bad61bd507e
Source4:        %{maven_central_mirror}/org/glassfish/hk2/osgi-resource-locator/1.0.3/osgi-resource-locator-1.0.3-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(org.glassfish.hk2.external:jakarta.inject) = 2.6.1
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api) = 1.3.5
BuildRequires:  mvn(org.javassist:javassist) = 3.30.2.GA
%description
HK2 dependency injection framework used by Jersey 2. Optional validation and
OSGi discovery support are omitted; the non-OSGi ServiceLoader API is retained.
%prep
%autosetup -c -T
install -d aop api utils locator osgiloc
(cd aop && unzip -q %{SOURCE0})
(cd api && unzip -q %{SOURCE1})
(cd utils && unzip -q %{SOURCE2})
(cd locator && unzip -q %{SOURCE3})
(cd osgiloc && unzip -q %{SOURCE4})
cp -p api/META-INF/LICENSE.md LICENSE
cp -p api/META-INF/NOTICE.md NOTICE
# Optional bean validation support is not needed by Jersey core and pulls in
# Hibernate Validator. Drop those two optional utility classes.
rm -f utils/org/glassfish/hk2/utilities/general/ValidatorUtilities.java \
    utils/org/glassfish/hk2/utilities/general/internal/MessageInterpolatorImpl.java
python3 - <<'PYEOF'
def pom(group, artifact, version, deps=()):
    body = ''.join('<dependency><groupId>%s</groupId><artifactId>%s</artifactId><version>%s</version></dependency>' % d for d in deps)
    return '<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>%s</groupId><artifactId>%s</artifactId><version>%s</version><packaging>jar</packaging><dependencies>%s</dependencies></project>' % (group, artifact, version, body)
v = '%{version}'
inject = ('org.glassfish.hk2.external', 'jakarta.inject', v)
aop = ('org.glassfish.hk2.external', 'aopalliance-repackaged', v)
ann = ('jakarta.annotation', 'jakarta.annotation-api', '1.3.5')
utils = ('org.glassfish.hk2', 'hk2-utils', v)
api = ('org.glassfish.hk2', 'hk2-api', v)
jva = ('org.javassist', 'javassist', '3.30.2-GA')
poms = {
    'aopalliance-repackaged': pom('org.glassfish.hk2.external', 'aopalliance-repackaged', v),
    'osgi-resource-locator': pom('org.glassfish.hk2', 'osgi-resource-locator', '1.0.3'),
    'hk2-api': pom('org.glassfish.hk2', 'hk2-api', v, [inject, utils, aop]),
    'hk2-utils': pom('org.glassfish.hk2', 'hk2-utils', v, [ann, inject]),
    'hk2-locator': pom('org.glassfish.hk2', 'hk2-locator', v, [inject, aop, api, utils, ann, jva]),
}
for artifact, xml in poms.items():
    open(artifact + '.pom', 'w').write(xml)
PYEOF
%build
export PYTHONHASHSEED=0
inject=$(xmvn-resolve org.glassfish.hk2.external:jakarta.inject:2.6.1)
ann=$(xmvn-resolve jakarta.annotation:jakarta.annotation-api:1.3.5)
jassist=$(xmvn-resolve org.javassist:javassist:3.30.2-GA)
compile_tree() {
    module="$1"
    artifact="$2"
    cp="$3"
    shift 3
    install -d "target/$artifact-classes"
    find "$@" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "target/$artifact-sources"
    if [ -n "$cp" ]; then
        javac --release 11 -encoding UTF-8 -cp "$cp" -d "target/$artifact-classes" @"target/$artifact-sources"
    else
        javac --release 11 -encoding UTF-8 -d "target/$artifact-classes" @"target/$artifact-sources"
    fi
    jar --create --file "target/$artifact.jar" -C "target/$artifact-classes" .
}
compile_tree aop aopalliance-repackaged '' aop
compile_tree osgiloc osgi-resource-locator '' osgiloc/org/glassfish/hk2/osgiresourcelocator/ServiceLoader.java
# hk2-api and hk2-utils intentionally have a small circular source dependency.
# Compile the combined trees once, then compile each artifact against that
# combined output so each jar contains only its own classes.
install -d target/hk2-combined
find api utils -type f -name '*.java' ! -name module-info.java | LC_ALL=C sort > target/hk2-combined-sources
javac --release 11 -encoding UTF-8 -cp "$inject:$ann:target/aopalliance-repackaged.jar" -d target/hk2-combined @target/hk2-combined-sources osgiloc/org/glassfish/hk2/osgiresourcelocator/ServiceLoader.java
compile_tree api hk2-api "$inject:$ann:target/aopalliance-repackaged.jar:target/hk2-combined" api
compile_tree utils hk2-utils "$inject:$ann:target/aopalliance-repackaged.jar:target/hk2-combined" utils
compile_tree locator hk2-locator "$inject:$ann:target/aopalliance-repackaged.jar:target/hk2-api.jar:target/hk2-utils.jar:$jassist" locator
# Preserve the Java service-loader registration needed to discover HK2.
install -d target/hk2-locator-services/META-INF/services
cp -p locator/META-INF/services/org.glassfish.hk2.extension.ServiceLocatorGenerator target/hk2-locator-services/META-INF/services/
jar --update --file target/hk2-locator.jar -C target/hk2-locator-services META-INF
%mvn_artifact aopalliance-repackaged.pom target/aopalliance-repackaged.jar
%mvn_artifact osgi-resource-locator.pom target/osgi-resource-locator.jar
%mvn_artifact hk2-api.pom target/hk2-api.jar
%mvn_artifact hk2-utils.pom target/hk2-utils.jar
%mvn_artifact hk2-locator.pom target/hk2-locator.jar
%install
export PYTHONHASHSEED=0
%mvn_install
%check
jar tf target/hk2-api.jar | grep -Fx 'org/glassfish/hk2/api/Factory.class'
jar tf target/hk2-api.jar | grep -Fx 'org/glassfish/hk2/utilities/binding/AbstractBinder.class'
jar tf target/hk2-locator.jar | grep -Fx 'META-INF/services/org.glassfish.hk2.extension.ServiceLocatorGenerator'
! jar tf target/hk2-utils.jar | grep -q 'ValidatorUtilities.class'
%files -f .mfiles
%license LICENSE
%changelog
%autochangelog
