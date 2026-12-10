# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           nimbus-oauth
Version:        11.28
Release:        %autorelease
Summary:        Nimbus OAuth 2.0 and OpenID Connect SDK
License:        Apache-2.0
URL:            https://connect2id.com/products/nimbus-oauth-openid-connect-sdk
VCS:            git:https://bitbucket.org/connect2id/oauth-2.0-sdk-with-openid-connect-extensions.git
#!RemoteAsset:  sha256:d60bb3bf4e03a5e405f9b16f4c2625de86089d6ce4f999bcc2548dcac090ae19
Source0:        %{maven_central_mirror}/com/github/stephenc/jcip/jcip-annotations/1.0-1/jcip-annotations-1.0-1-sources.jar
#!RemoteAsset:  sha256:9a154c802659594d8745a0e364bd2e6b418e010268467cd222354445dd77d626
Source1:        %{maven_central_mirror}/com/nimbusds/content-type/2.3/content-type-2.3-sources.jar
#!RemoteAsset:  sha256:8d37da312db366d702bd7254df6bceca0a7814e18da9c32db9cc1d8ca038c468
Source2:        %{maven_central_mirror}/com/nimbusds/lang-tag/1.7/lang-tag-1.7-sources.jar
#!RemoteAsset:  sha256:517ead0d3f053b7dffc0527b5c065dbba88fe509bd0649ccdd4c01de53152004
Source3:        %{maven_central_mirror}/com/nimbusds/nimbus-jose-jwt/10.4.2/nimbus-jose-jwt-10.4.2-sources.jar
#!RemoteAsset:  sha256:524697d9e332bb688e3e48f8f466d8022f4aaf87a364686543e6f7735810f311
Source4:        %{maven_central_mirror}/com/nimbusds/oauth2-oidc-sdk/%{version}/oauth2-oidc-sdk-%{version}-sources.jar
Source5:        LICENSE
Patch1:         0001-json-smart-2.4-compatibility.patch
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(com.google.errorprone:error_prone_annotations)
BuildRequires:  mvn(com.google.crypto.tink:tink)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(net.minidev:json-smart)
BuildRequires:  mvn(net.minidev:accessors-smart)
BuildRequires:  mvn(org.ow2.asm:asm)

%description
Nimbus JOSE JWT and OAuth 2.0/OpenID Connect SDK artifacts used by the Hive
metastore OAuth2/JWT authenticator. The optional SAML assertion, servlet
helper, and pairwise-subject SIV integrations are omitted; Hive uses JWT
validation and token introspection.

%prep
%autosetup -c -T -N
for spec in 'jcip %{SOURCE0}' 'content-type %{SOURCE1}' 'lang-tag %{SOURCE2}' 'nimbus-jose-jwt %{SOURCE3}' 'oauth2-oidc-sdk %{SOURCE4}'; do
    set -- $spec
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE5} LICENSE
patch -d oauth2-oidc-sdk -p1 < %{PATCH1}
rm -rf oauth2-oidc-sdk/com/nimbusds/oauth2/sdk/assertions/saml2
rm -f oauth2-oidc-sdk/com/nimbusds/oauth2/sdk/http/JakartaServletUtils.java \
    oauth2-oidc-sdk/com/nimbusds/oauth2/sdk/http/ServletUtils.java \
    oauth2-oidc-sdk/com/nimbusds/openid/connect/sdk/id/SIVAESBasedPairwiseSubjectCodec.java

%build
install -d target/{jcip,content-type,lang-tag,nimbus-jose-jwt,oauth2-oidc-sdk}-classes
GSON=$(xmvn-resolve com.google.code.gson:gson)
ERRORPRONE=$(xmvn-resolve com.google.errorprone:error_prone_annotations)
TINK=$(xmvn-resolve com.google.crypto.tink:tink)
BCPROV=$(xmvn-resolve org.bouncycastle:bcprov-jdk18on)
BCUTIL=$(xmvn-resolve org.bouncycastle:bcutil-jdk18on)
BCPKIX=$(xmvn-resolve org.bouncycastle:bcpkix-jdk18on)
JSONSMART=$(xmvn-resolve net.minidev:json-smart)
ACCESSORS=$(xmvn-resolve net.minidev:accessors-smart)
ASM=$(xmvn-resolve org.ow2.asm:asm)
JSON_CP="$JSONSMART:$ACCESSORS:$ASM"
CRYPTO_CP="$GSON:$ERRORPRONE:$TINK:$BCPROV:$BCUTIL:$BCPKIX"

compile() {
    name=$1
    classpath=$2
    find "$name" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "target/$name-sources"
    javac --release 11 -encoding UTF-8 -cp "$classpath" -d "target/$name-classes" @"target/$name-sources"
    jar --create --file "target/$name.jar" -C "target/$name-classes" .
}
compile jcip ''
compile content-type ''
compile lang-tag ''
compile nimbus-jose-jwt "target/jcip-classes:$JSON_CP:$CRYPTO_CP"
compile oauth2-oidc-sdk "target/jcip-classes:target/content-type-classes:target/lang-tag-classes:target/nimbus-jose-jwt-classes:$JSON_CP:$CRYPTO_CP"

# Country-code resources are loaded from the default package.
for f in oauth2-oidc-sdk/iso3166*.properties; do
    install -D "$f" "target/oauth2-oidc-sdk-classes/${f#oauth2-oidc-sdk/}"
done
jar --create --file target/oauth2-oidc-sdk.jar -C target/oauth2-oidc-sdk-classes .

cat > jcip.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.github.stephenc.jcip</groupId><artifactId>jcip-annotations</artifactId><version>1.0-1</version><packaging>jar</packaging></project>
POM
cat > content-type.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.nimbusds</groupId><artifactId>content-type</artifactId><version>2.3</version><packaging>jar</packaging></project>
POM
cat > lang-tag.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.nimbusds</groupId><artifactId>lang-tag</artifactId><version>1.7</version><packaging>jar</packaging></project>
POM
cat > nimbus-jose-jwt.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.nimbusds</groupId><artifactId>nimbus-jose-jwt</artifactId><version>10.4.2</version><packaging>jar</packaging><dependencies><dependency><groupId>com.github.stephenc.jcip</groupId><artifactId>jcip-annotations</artifactId><version>1.0-1</version></dependency><dependency><groupId>com.google.code.gson</groupId><artifactId>gson</artifactId><version>2.13.2</version></dependency><dependency><groupId>com.google.crypto.tink</groupId><artifactId>tink</artifactId><version>1.16.0</version></dependency><dependency><groupId>org.bouncycastle</groupId><artifactId>bcprov-jdk18on</artifactId><version>1.82</version></dependency><dependency><groupId>org.bouncycastle</groupId><artifactId>bcutil-jdk18on</artifactId><version>1.82</version></dependency><dependency><groupId>org.bouncycastle</groupId><artifactId>bcpkix-jdk18on</artifactId><version>1.82</version></dependency></dependencies></project>
POM
cat > oauth2-oidc-sdk.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>com.nimbusds</groupId><artifactId>oauth2-oidc-sdk</artifactId><version>%{version}</version><packaging>jar</packaging><dependencies><dependency><groupId>com.github.stephenc.jcip</groupId><artifactId>jcip-annotations</artifactId><version>1.0-1</version></dependency><dependency><groupId>com.nimbusds</groupId><artifactId>content-type</artifactId><version>2.3</version></dependency><dependency><groupId>com.nimbusds</groupId><artifactId>lang-tag</artifactId><version>1.7</version></dependency><dependency><groupId>com.nimbusds</groupId><artifactId>nimbus-jose-jwt</artifactId><version>10.4.2</version></dependency><dependency><groupId>net.minidev</groupId><artifactId>json-smart</artifactId><version>2.4.10</version></dependency><dependency><groupId>net.minidev</groupId><artifactId>accessors-smart</artifactId><version>2.4.9</version></dependency></dependencies></project>
POM
%mvn_artifact jcip.pom target/jcip.jar
%mvn_artifact content-type.pom target/content-type.jar
%mvn_artifact lang-tag.pom target/lang-tag.jar
%mvn_artifact nimbus-jose-jwt.pom target/nimbus-jose-jwt.jar
%mvn_artifact oauth2-oidc-sdk.pom target/oauth2-oidc-sdk.jar

%install
%mvn_install

%check
jar tf target/nimbus-jose-jwt.jar | grep -Fx 'com/nimbusds/jwt/JWTClaimsSet.class'
jar tf target/oauth2-oidc-sdk.jar | grep -Fx 'com/nimbusds/oauth2/sdk/TokenIntrospectionRequest.class'
jar tf target/oauth2-oidc-sdk.jar | grep -Fx 'iso3166_1alpha2-codes.properties'
! jar tf target/oauth2-oidc-sdk.jar | grep -q 'saml2'
cat > TestNimbus.java <<'JAVA'
import com.nimbusds.jose.util.JSONObjectUtils;
import com.nimbusds.oauth2.sdk.id.ClientID;
public class TestNimbus {
  public static void main(String[] args) throws Exception {
    if (!Long.valueOf(1).equals(JSONObjectUtils.parse("{\"a\":1}").get("a"))) {
      throw new AssertionError("JSON parse failed");
    }
    if (!"client".equals(new ClientID("client").getValue())) {
      throw new AssertionError("ClientID failed");
    }
  }
}
JAVA
CP="target/jcip.jar:target/content-type.jar:target/lang-tag.jar:target/nimbus-jose-jwt.jar:target/oauth2-oidc-sdk.jar:$(xmvn-resolve com.google.code.gson:gson):$(xmvn-resolve net.minidev:json-smart):$(xmvn-resolve net.minidev:accessors-smart):$(xmvn-resolve org.ow2.asm:asm)"
javac -cp "$CP" TestNimbus.java
java -cp "$CP:." TestNimbus

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
