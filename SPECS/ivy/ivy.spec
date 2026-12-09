# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           ivy
Version:        2.5.3
Release:        %autorelease
Summary:        Apache Ivy dependency manager
License:        Apache-2.0
URL:            https://ant.apache.org/ivy/
VCS:            git:https://github.com/apache/ant-ivy.git
#!RemoteAsset:  sha256:0bbabcdf843ceea1102548f95f932c7cc40822703087c154083edfecc7b9b856
Source0:        %{maven_central_mirror}/org/apache/ivy/ivy/%{version}/ivy-%{version}-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.jcraft:jsch) = 0.1.55
BuildRequires:  mvn(com.jcraft:jzlib)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.httpcomponents:httpclient)
BuildRequires:  mvn(org.apache.httpcomponents:httpcore)
BuildRequires:  mvn(oro:oro) = 2.0.8

%description
Apache Ivy is a dependency manager used by Ant, Spark, and other Java build
and runtime tooling.

The Commons VFS resolver, Bouncy Castle OpenPGP signer, and jsch-agentproxy
integration are omitted from this reduced build. SSH/SFTP, HTTP, Ant, and glob
matching support remain enabled.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
cp -p META-INF/LICENSE LICENSE
cp -p META-INF/NOTICE NOTICE
rm -rf org/apache/ivy/plugins/repository/vfs \
       org/apache/ivy/plugins/signer/bouncycastle
rm -f org/apache/ivy/plugins/resolver/VfsResolver.java
python3 - <<'PATCH'
p = 'org/apache/ivy/plugins/repository/ssh/SshCache.java'
s = open(p).read()
for line in (
    'import com.jcraft.jsch.agentproxy.Connector;\n',
    'import com.jcraft.jsch.agentproxy.ConnectorFactory;\n',
    'import com.jcraft.jsch.agentproxy.RemoteIdentityRepository;\n',
):
    s = s.replace(line, '')
s = s.replace('''        try {
            Connector con = ConnectorFactory.getDefault().createConnector();
            jsch.setIdentityRepository(new RemoteIdentityRepository(con));
            return true;
        } catch (Exception e) {
            Message.verbose(":: SSH :: Failure connecting to agent :: " + e.toString());
            return false;
        }
''', '''        Message.verbose(":: SSH :: ssh-agent integration is not available in this build");
        return false;
''')
open(p, 'w').write(s)
PATCH
cat > ivy.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>org.apache.ivy</groupId>
  <artifactId>ivy</artifactId>
  <version>%{version}</version>
  <packaging>jar</packaging>
  <dependencies>
    <dependency><groupId>org.apache.ant</groupId><artifactId>ant</artifactId><version>1.10.15</version><optional>true</optional></dependency>
    <dependency><groupId>org.apache.httpcomponents</groupId><artifactId>httpclient</artifactId><version>4.5.14</version><optional>true</optional></dependency>
    <dependency><groupId>oro</groupId><artifactId>oro</artifactId><version>2.0.8</version><optional>true</optional></dependency>
    <dependency><groupId>com.jcraft</groupId><artifactId>jsch</artifactId><version>0.1.55</version><optional>true</optional></dependency>
  </dependencies>
</project>
POM

%build
ant=$(xmvn-resolve org.apache.ant:ant)
httpclient=$(xmvn-resolve org.apache.httpcomponents:httpclient)
httpcore=$(xmvn-resolve org.apache.httpcomponents:httpcore)
jsch=$(xmvn-resolve com.jcraft:jsch:0.1.55)
jzlib=$(xmvn-resolve com.jcraft:jzlib)
oro=$(xmvn-resolve oro:oro:2.0.8)
classpath="$ant:$httpclient:$httpcore:$jsch:$jzlib:$oro"
install -d target/classes
find org -type f -name '*.java' -print | LC_ALL=C sort > sources
javac --release 8 -encoding UTF-8 -cp "$classpath" -d target/classes @sources
(find . -type f ! -name '*.java' ! -name sources ! -name ivy.pom -print0 | tar --null -cf - -T -) | \
    (cd target/classes && tar xf -)
jar --create --file target/ivy.jar -C target/classes .
%mvn_artifact ivy.pom target/ivy.jar

%install
%mvn_install

%check
jar tf target/ivy.jar | grep -Fx 'org/apache/ivy/Ivy.class'
jar tf target/ivy.jar | grep -Fx 'org/apache/ivy/util/url/HttpClientHandler.class'
! jar tf target/ivy.jar | grep -q 'plugins/repository/vfs/'

%files -f .mfiles
%doc NOTICE
%license LICENSE

%changelog
%autochangelog
