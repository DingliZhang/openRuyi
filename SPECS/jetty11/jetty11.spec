# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0
%global maven_central_mirror https://maven.aliyun.com/repository/central
Name:           jetty11
Version:        11.0.26
Release:        %autorelease
Summary:        Jetty 11 HTTP client and server modules
License:        Apache-2.0 OR EPL-2.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:f59385d8d0e21ca4d9aeafd8e54ee3983bbac02edbdb917faefbe1a9f99c7028
Source0:        %{maven_central_mirror}/org/eclipse/jetty/jetty-util/%{version}/jetty-util-%{version}-sources.jar
#!RemoteAsset:  sha256:ac81b4194df4b9d437bd4525d510e24391620dc068b3f0236c31922515ec42fe
Source1:        %{maven_central_mirror}/org/eclipse/jetty/jetty-jmx/%{version}/jetty-jmx-%{version}-sources.jar
#!RemoteAsset:  sha256:10dbe2ec9755a22150689b2919e510054ab9a76dfdcdc130e2ac04407ab2a81e
Source2:        %{maven_central_mirror}/org/eclipse/jetty/jetty-io/%{version}/jetty-io-%{version}-sources.jar
#!RemoteAsset:  sha256:9e3341b7365b7fed426257cb0fee04fb9acf2070fef61644cfc51830f85c0bb7
Source3:        %{maven_central_mirror}/org/eclipse/jetty/jetty-http/%{version}/jetty-http-%{version}-sources.jar
#!RemoteAsset:  sha256:11ef73c783881f4fe69c16b0735cb70f77d0323cbe2d8487fdce74972bbe236d
Source4:        %{maven_central_mirror}/org/eclipse/jetty/jetty-server/%{version}/jetty-server-%{version}-sources.jar
#!RemoteAsset:  sha256:49bafb4d79a9d082d3c47fab3f3a7ce69ff21cb175949b427b504b76e61db4ed
Source5:        %{maven_central_mirror}/org/eclipse/jetty/jetty-security/%{version}/jetty-security-%{version}-sources.jar
#!RemoteAsset:  sha256:b6a825d7497870a79305c7988c2df8350ce0eef25f4fa2902234df3678bfe672
Source6:        %{maven_central_mirror}/org/eclipse/jetty/jetty-util-ajax/%{version}/jetty-util-ajax-%{version}-sources.jar
#!RemoteAsset:  sha256:2c2c3aa550181268375532b78236c3e07d6367955d22f4ef9309073bf351fe93
Source7:        %{maven_central_mirror}/org/eclipse/jetty/jetty-servlet/%{version}/jetty-servlet-%{version}-sources.jar
#!RemoteAsset:  sha256:4a5030732bd52a8dd0bec0bc4d004b5f8699bd5d8e5cae1fc38e9ffebf6a5c7b
Source8:        %{maven_central_mirror}/org/eclipse/jetty/jetty-alpn-client/%{version}/jetty-alpn-client-%{version}-sources.jar
#!RemoteAsset:  sha256:be40b65c4ffa0b63915394e5b798f90e94ffaa24e08e693dfd8b41bf0f6d981c
Source9:        %{maven_central_mirror}/org/eclipse/jetty/jetty-client/%{version}/jetty-client-%{version}-sources.jar
#!RemoteAsset:  sha256:2b3d54439cc7f8e882c3ca7a9986d7c3228e5a396c9a826d3c19de82582f3842
Source10:        %{maven_central_mirror}/org/eclipse/jetty/jetty-proxy/%{version}/jetty-proxy-%{version}-sources.jar
BuildArch:      noarch
BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(jakarta.servlet:jakarta.servlet-api) = 5.0.0
BuildRequires:  mvn(org.slf4j:slf4j-api) = 2.0.17
%description
Jetty 11 client, server, servlet, and proxy modules built from upstream
sources. These modules use the jakarta.servlet namespace and are required by
Apache Spark.
%prep
%autosetup -c -T
for module in jetty-util jetty-jmx jetty-io jetty-http jetty-server jetty-security jetty-util-ajax jetty-servlet jetty-alpn-client jetty-client jetty-proxy; do install -d "$module"; done
unzip -q %{SOURCE0} -d jetty-util
unzip -q %{SOURCE1} -d jetty-jmx
unzip -q %{SOURCE2} -d jetty-io
unzip -q %{SOURCE3} -d jetty-http
unzip -q %{SOURCE4} -d jetty-server
unzip -q %{SOURCE5} -d jetty-security
unzip -q %{SOURCE6} -d jetty-util-ajax
unzip -q %{SOURCE7} -d jetty-servlet
unzip -q %{SOURCE8} -d jetty-alpn-client
unzip -q %{SOURCE9} -d jetty-client
unzip -q %{SOURCE10} -d jetty-proxy
cp -p jetty-util/META-INF/LICENSE LICENSE
cp -p jetty-util/META-INF/NOTICE.txt NOTICE
python3 - <<'PYEOF'
deps = {
'jetty-util': [('org.slf4j','slf4j-api')],
'jetty-jmx': [('org.eclipse.jetty','jetty-util'),('org.slf4j','slf4j-api')],
'jetty-io': [('org.eclipse.jetty','jetty-util'),('org.eclipse.jetty','jetty-jmx'),('org.slf4j','slf4j-api')],
'jetty-http': [('org.eclipse.jetty','jetty-util'),('org.eclipse.jetty','jetty-io'),('org.slf4j','slf4j-api')],
'jetty-server': [('jakarta.servlet','jakarta.servlet-api'),('org.eclipse.jetty','jetty-http'),('org.eclipse.jetty','jetty-io'),('org.eclipse.jetty','jetty-jmx'),('org.slf4j','slf4j-api')],
'jetty-security': [('org.eclipse.jetty','jetty-server'),('org.slf4j','slf4j-api')],
'jetty-util-ajax': [('org.eclipse.jetty','jetty-util'),('org.slf4j','slf4j-api')],
'jetty-servlet': [('org.eclipse.jetty','jetty-security'),('org.eclipse.jetty','jetty-util-ajax'),('org.eclipse.jetty','jetty-jmx'),('org.slf4j','slf4j-api')],
'jetty-alpn-client': [('org.eclipse.jetty','jetty-io'),('org.slf4j','slf4j-api')],
'jetty-client': [('org.eclipse.jetty','jetty-alpn-client'),('org.eclipse.jetty','jetty-http'),('org.eclipse.jetty','jetty-io'),('org.eclipse.jetty','jetty-jmx'),('org.slf4j','slf4j-api')],
'jetty-proxy': [('org.eclipse.jetty','jetty-client'),('org.eclipse.jetty','jetty-util'),('org.eclipse.jetty','jetty-servlet'),('org.slf4j','slf4j-api')],
}
version = '11.0.26'
for artifact, dependencies in deps.items():
    lines = ['<project xmlns="http://maven.apache.org/POM/4.0.0">','  <modelVersion>4.0.0</modelVersion>','  <groupId>org.eclipse.jetty</groupId>','  <artifactId>'+artifact+'</artifactId>','  <version>'+version+'</version>','  <packaging>jar</packaging>','  <dependencies>']
    for group, dep in dependencies:
        depver = '5.0.0' if dep == 'jakarta.servlet-api' else '2.0.17' if dep == 'slf4j-api' else version
        lines += ['    <dependency>','      <groupId>'+group+'</groupId>','      <artifactId>'+dep+'</artifactId>','      <version>'+depver+'</version>','    </dependency>']
    lines += ['  </dependencies>','</project>']
    open(artifact + '.pom', 'w').write('\n'.join(lines) + '\n')
PYEOF
%build
servlet=$(xmvn-resolve jakarta.servlet:jakarta.servlet-api:5.0.0)
slf4j=$(xmvn-resolve org.slf4j:slf4j-api:2.0.17)
compile() {
    module="$1"
    install -d "$module/classes"
    find "$module/org" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 11 -encoding UTF-8 -cp "$2" -d "$module/classes" @"$module/sources"
    cp -a "$module/META-INF" "$module/classes/" 2>/dev/null || true
    jar --create --file "target/$module.jar" -C "$module/classes" .
}
install -d target
compile jetty-util "$servlet:$slf4j"
compile jetty-jmx target/jetty-util.jar:"$slf4j"
compile jetty-io target/jetty-util.jar:target/jetty-jmx.jar:"$slf4j"
compile jetty-http target/jetty-util.jar:target/jetty-io.jar:target/jetty-jmx.jar:"$slf4j"
compile jetty-server "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar
compile jetty-security "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar:target/jetty-server.jar
compile jetty-util-ajax target/jetty-util.jar:"$slf4j"
compile jetty-servlet "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar:target/jetty-server.jar:target/jetty-security.jar:target/jetty-util-ajax.jar
compile jetty-alpn-client target/jetty-io.jar:target/jetty-util.jar:"$slf4j"
compile jetty-client "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar:target/jetty-alpn-client.jar
compile jetty-proxy "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-client.jar:target/jetty-server.jar:target/jetty-security.jar:target/jetty-servlet.jar
for module in jetty-util jetty-jmx jetty-io jetty-http jetty-server jetty-security jetty-util-ajax jetty-servlet jetty-alpn-client jetty-client jetty-proxy; do
    %mvn_compat_version "org.eclipse.jetty:$module" %{version}
    %mvn_artifact "$module.pom" "target/$module.jar"
done
%install
%mvn_install
%check
jar tf target/jetty-server.jar | grep -Fx 'org/eclipse/jetty/server/Server.class'
jar tf target/jetty-client.jar | grep -Fx 'org/eclipse/jetty/client/HttpClient.class'
jar tf target/jetty-proxy.jar | grep -Fx 'org/eclipse/jetty/proxy/ProxyServlet.class'
%files -f .mfiles
%license LICENSE NOTICE
%changelog
%autochangelog
