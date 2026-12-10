# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jersey2-support-apis
Version:        1.0
Release:        %autorelease
Summary:        Small javax-namespace APIs used by Jersey 2
License:        Apache-2.0 AND (EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0)
URL:            https://eclipse-ee4j.github.io/jersey/
#!RemoteAsset:  sha256:fbbadf59b395bf326910de95682eaaa83dcc0f1d65cd4a077c6988deff6a527a
Source0:        %{maven_central_mirror}/org/glassfish/hk2/external/jakarta.inject/2.6.1/jakarta.inject-2.6.1-sources.jar
#!RemoteAsset:  sha256:f8f52ce9df5d5d29c1778183d48214624caa36be202a7eff2cef5a0519f2aa53
Source1:        %{maven_central_mirror}/com/sun/activation/jakarta.activation/1.2.2/jakarta.activation-1.2.2-sources.jar
#!RemoteAsset:  sha256:19c594e00f04d7f3953a065d798d9ee5edf37d00e01e5894babd61bc7652fa5c
Source2:        %{maven_central_mirror}/jakarta/validation/jakarta.validation-api/2.0.2/jakarta.validation-api-2.0.2-sources.jar
#!RemoteAsset:  sha256:1dcfe6fddc1ce8bcecc47a6a925f2c02a11370c1d777f912f50051d3e507a7bf
Source3:        %{maven_central_mirror}/jakarta/annotation/jakarta.annotation-api/1.3.4/jakarta.annotation-api-1.3.4-sources.jar
Source4:        LICENSE-apache
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
%description
Small javax-namespace injection, activation, and validation APIs used by
Jersey 2.
%prep
%autosetup -c -T
install -d inject activation validation annotation
(cd inject && unzip -q %{SOURCE0})
(cd activation && unzip -q %{SOURCE1})
(cd validation && unzip -q %{SOURCE2})
(cd annotation && unzip -q %{SOURCE3})
cp -p inject/META-INF/LICENSE.md LICENSE-inject
cp -p inject/META-INF/NOTICE.md NOTICE-inject
cp -p activation/META-INF/LICENSE.md LICENSE-activation
cp -p activation/META-INF/NOTICE.md NOTICE-activation
cp -p %{SOURCE4} LICENSE-validation
cp -p annotation/META-INF/LICENSE.md LICENSE-annotation
cp -p annotation/META-INF/NOTICE.md NOTICE-annotation
cat > jakarta.inject.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.glassfish.hk2.external</groupId><artifactId>jakarta.inject</artifactId><version>2.6.1</version><packaging>jar</packaging></project>
POM
cat > jakarta.activation.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.sun.activation</groupId><artifactId>jakarta.activation</artifactId><version>1.2.2</version><packaging>jar</packaging></project>
POM
cat > jakarta.annotation-api.pom <<'POMANN'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.annotation</groupId><artifactId>jakarta.annotation-api</artifactId><version>1.3.4</version><packaging>jar</packaging></project>
POMANN
cat > jakarta.validation-api.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>jakarta.validation</groupId><artifactId>jakarta.validation-api</artifactId><version>2.0.2</version><packaging>jar</packaging></project>
POM
%build
compile_one() {
    module="$1"
    artifact="$2"
    install -d "target/$module-classes"
    find "$module" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "target/$module-sources"
    javac --release 11 -encoding UTF-8 -d "target/$module-classes" @"target/$module-sources"
    jar --create --file "target/$artifact.jar" -C "target/$module-classes" .
}
compile_one inject jakarta.inject
compile_one activation jakarta.activation
compile_one validation jakarta.validation-api
compile_one annotation jakarta.annotation-api
%mvn_artifact jakarta.inject.pom target/jakarta.inject.jar
%mvn_artifact jakarta.activation.pom target/jakarta.activation.jar
%mvn_artifact jakarta.validation-api.pom target/jakarta.validation-api.jar
%mvn_artifact jakarta.annotation-api.pom target/jakarta.annotation-api.jar
%install
%mvn_install
%check
jar tf target/jakarta.inject.jar | grep -Fx 'javax/inject/Inject.class'
jar tf target/jakarta.activation.jar | grep -Fx 'javax/activation/DataSource.class'
jar tf target/jakarta.validation-api.jar | grep -Fx 'javax/validation/Validator.class'
jar tf target/jakarta.annotation-api.jar | grep -Fx 'javax/annotation/PostConstruct.class'
%files -f .mfiles
%license LICENSE-inject LICENSE-activation LICENSE-validation LICENSE-annotation
%changelog
%autochangelog
