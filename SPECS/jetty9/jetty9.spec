# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           jetty9
Version:        9.4.58.v20250814
Release:        %autorelease
Summary:        Jetty 9 HTTP server core modules
License:        Apache-2.0 OR EPL-1.0
URL:            https://jetty.org/
VCS:            git:https://github.com/jetty/jetty.project.git
#!RemoteAsset:  sha256:f0217ccfa6342055e69dc4116b2d9b3f1b4cf4586633b9b85cb2806da1c3df7e
Source0:        %{maven_central_mirror}/org/eclipse/jetty/jetty-util/9.4.58.v20250814/jetty-util-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:3f00b9d0ecf77eba4ed451822570d56864c54dd91d9a5d68409024b49c37cff5
Source1:        %{maven_central_mirror}/org/eclipse/jetty/jetty-jmx/9.4.58.v20250814/jetty-jmx-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:ca584b5b5078dd9568e81c70a8ff05c1d76eb2c5203ab4abdcb455f8c8133f93
Source2:        %{maven_central_mirror}/org/eclipse/jetty/jetty-io/9.4.58.v20250814/jetty-io-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:d132a5af1abd76736f259c37b725f0d056f4162284425e8d74ebaf1e38ec0377
Source3:        %{maven_central_mirror}/org/eclipse/jetty/jetty-http/9.4.58.v20250814/jetty-http-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:45815da72c11ba6394f2efc7a6923e81a9c31444d51f7a5a56b25dd421830d42
Source4:        %{maven_central_mirror}/org/eclipse/jetty/jetty-server/9.4.58.v20250814/jetty-server-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:aa63bf59deba777ae7785b8cb357f752747a486a2292b692cf7f8c48bd8bba85
Source5:        %{maven_central_mirror}/org/eclipse/jetty/jetty-security/9.4.58.v20250814/jetty-security-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:69cfa1897594a05b95698cdc75bf2f2378daaabd1524e475cbc6cfe8dea7e4cf
Source6:        %{maven_central_mirror}/org/eclipse/jetty/jetty-util-ajax/9.4.58.v20250814/jetty-util-ajax-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:cc133bbaefbaf6e70a0bb14a6541e0ca0d5ac5f03acc4e25eec363887d7e0b51
Source7:        %{maven_central_mirror}/org/eclipse/jetty/jetty-servlet/9.4.58.v20250814/jetty-servlet-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:16cf1ee3d6dfb98b8080793b659100cc22e46dbabbf21374485e681d42829239
Source8:        %{maven_central_mirror}/org/eclipse/jetty/jetty-xml/9.4.58.v20250814/jetty-xml-9.4.58.v20250814-sources.jar
#!RemoteAsset:  sha256:5c5e163bcdf0ecb6dfcbecdacb5729a4cbdaf2da2f46214d43f2ef3465be5f96
Source9:        %{maven_central_mirror}/org/eclipse/jetty/jetty-webapp/9.4.58.v20250814/jetty-webapp-9.4.58.v20250814-sources.jar
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  jakarta-servlet-api
BuildRequires:  slf4j2

%description
Core Jetty 9 server modules built from upstream sources.

%prep
%autosetup -c -T
for module in jetty-util jetty-jmx jetty-io jetty-http jetty-server jetty-security jetty-util-ajax jetty-servlet jetty-xml jetty-webapp; do install -d "$module"; done
unzip -q %{SOURCE0} -d jetty-util
unzip -q %{SOURCE1} -d jetty-jmx
unzip -q %{SOURCE2} -d jetty-io
unzip -q %{SOURCE3} -d jetty-http
unzip -q %{SOURCE4} -d jetty-server
unzip -q %{SOURCE5} -d jetty-security
unzip -q %{SOURCE6} -d jetty-util-ajax
unzip -q %{SOURCE7} -d jetty-servlet
unzip -q %{SOURCE8} -d jetty-xml
unzip -q %{SOURCE9} -d jetty-webapp
cp -p jetty-util/META-INF/LICENSE LICENSE
cp -p jetty-util/META-INF/NOTICE.txt NOTICE
python3 - <<'PATCH'
p = 'jetty-server/org/eclipse/jetty/server/handler/ContextHandler.java'
s = open(p).read()
needle = "    public static class StaticContext extends AttributesMap implements ServletContext\n    {\n"
methods = """        @Override
        public int getSessionTimeout()
        {
            return 0;
        }

        @Override
        public void setSessionTimeout(int sessionTimeout)
        {
        }

        @Override
        public String getRequestCharacterEncoding()
        {
            return null;
        }

        @Override
        public void setRequestCharacterEncoding(String encoding)
        {
        }

        @Override
        public String getResponseCharacterEncoding()
        {
            return null;
        }

        @Override
        public void setResponseCharacterEncoding(String encoding)
        {
        }

        @Override
        public ServletRegistration.Dynamic addJspFile(String servletName, String jspFile)
        {
            return null;
        }

"""
if needle not in s:
    raise SystemExit('StaticContext insertion point not found')
s = s.replace(needle, needle + methods, 1)
open(p, 'w').write(s)
PATCH
python3 - <<'PYEOF'
deps = {'jetty-util': [('jakarta.servlet', 'jakarta.servlet-api'), ('org.slf4j', 'slf4j-api')], 'jetty-jmx': [('org.eclipse.jetty', 'jetty-util')], 'jetty-io': [('org.eclipse.jetty', 'jetty-util'), ('org.eclipse.jetty', 'jetty-jmx')], 'jetty-http': [('org.eclipse.jetty', 'jetty-util'), ('org.eclipse.jetty', 'jetty-io'), ('jakarta.servlet', 'jakarta.servlet-api')], 'jetty-server': [('jakarta.servlet', 'jakarta.servlet-api'), ('org.eclipse.jetty', 'jetty-http'), ('org.eclipse.jetty', 'jetty-io'), ('org.eclipse.jetty', 'jetty-jmx')], 'jetty-security': [('org.eclipse.jetty', 'jetty-server')], 'jetty-util-ajax': [('org.eclipse.jetty', 'jetty-util'), ('jakarta.servlet', 'jakarta.servlet-api')], 'jetty-servlet': [('org.eclipse.jetty', 'jetty-security'), ('org.eclipse.jetty', 'jetty-util-ajax'), ('org.eclipse.jetty', 'jetty-jmx')], 'jetty-xml': [('org.eclipse.jetty', 'jetty-util')], 'jetty-webapp': [('org.eclipse.jetty', 'jetty-xml'), ('org.eclipse.jetty', 'jetty-servlet'), ('org.eclipse.jetty', 'jetty-jmx')]}
version = '9.4.58.v20250814'
for artifact, dependencies in deps.items():
    lines = ['<project xmlns="http://maven.apache.org/POM/4.0.0">','  <modelVersion>4.0.0</modelVersion>','  <groupId>org.eclipse.jetty</groupId>','  <artifactId>'+artifact+'</artifactId>','  <version>'+version+'</version>','  <packaging>jar</packaging>']
    if dependencies:
        lines.append('  <dependencies>')
        for group, dep in dependencies:
            depver = '4.0.4' if dep == 'jakarta.servlet-api' else '2.0.17' if dep == 'slf4j-api' else version
            lines += ['    <dependency>','      <groupId>'+group+'</groupId>','      <artifactId>'+dep+'</artifactId>','      <version>'+depver+'</version>','    </dependency>']
        lines.append('  </dependencies>')
    lines.append('</project>')
    open(artifact + '.pom', 'w').write('\n'.join(lines) + '\n')
PYEOF

%build
install -d target
servlet=/usr/share/java/jakarta-servlet-api/jakarta.servlet-api.jar
slf4j=/usr/share/java/slf4j2/slf4j-api.jar
compile() {
    module="$1"
    install -d "$module/classes"
    find "$module/org" -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > "$module/sources"
    javac --release 8 -encoding UTF-8 -cp "$2" -d "$module/classes" @"$module/sources"
    cp -a "$module/META-INF" "$module/classes/" 2>/dev/null || true
    jar --create --file "target/$module.jar" -C "$module/classes" .
}
compile jetty-util "$servlet:$slf4j"
compile jetty-jmx target/jetty-util.jar:"$slf4j"
compile jetty-io target/jetty-util.jar:target/jetty-jmx.jar:"$servlet:$slf4j"
compile jetty-http target/jetty-util.jar:target/jetty-io.jar:target/jetty-jmx.jar:"$servlet:$slf4j"
compile jetty-server "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar
compile jetty-security "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar:target/jetty-server.jar
compile jetty-util-ajax target/jetty-util.jar:"$servlet:$slf4j"
compile jetty-servlet "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar:target/jetty-server.jar:target/jetty-security.jar:target/jetty-util-ajax.jar
compile jetty-xml target/jetty-util.jar:"$slf4j"
compile jetty-webapp "$servlet:$slf4j":target/jetty-util.jar:target/jetty-http.jar:target/jetty-io.jar:target/jetty-jmx.jar:target/jetty-server.jar:target/jetty-security.jar:target/jetty-util-ajax.jar:target/jetty-servlet.jar:target/jetty-xml.jar
for module in jetty-util jetty-jmx jetty-io jetty-http jetty-server jetty-security jetty-util-ajax jetty-servlet jetty-xml jetty-webapp; do
    %mvn_artifact "$module.pom" "target/$module.jar"
done

%install
%mvn_install

%check
jar tf target/jetty-server.jar | grep -Fx 'org/eclipse/jetty/server/Server.class'
jar tf target/jetty-webapp.jar | grep -Fx 'org/eclipse/jetty/webapp/WebAppContext.class'

%files -f .mfiles
%license LICENSE NOTICE

%changelog
%autochangelog
