# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ant-contrib
Version:        1.0b3
Release:        %autorelease
Summary:        Additional tasks and control structures for Apache Ant
License:        Apache-2.0 AND Apache-1.1
URL:            https://ant-contrib.sourceforge.net/
#!RemoteAsset:  sha256:5c180feaca2704d914054a1e6b453673cc9b65cfb3da307aff17439a9aa09d6b
Source0:        https://downloads.sourceforge.net/project/ant-contrib/ant-contrib/%{version}/ant-contrib-%{version}-src.tar.bz2
#!RemoteAsset:  sha256:0ebabaca687fc8ed7126b18ab2d4d87e1ed5ae366adaa87f7093758ea20af42f
Source1:        https://maven.aliyun.com/repository/central/ant-contrib/ant-contrib/%{version}/ant-contrib-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
Patch2000:      2000-handle-bcel-type-descriptors.patch
Patch2001:      2001-resolve-antserver-destinations-in-project.patch
Patch2002:      2002-use-portable-ant-test-projects.patch
Patch2003:      2003-restore-documented-assert-task.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j -- -Dmaven.compiler.release=8 -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.ant:ant-testutil)
BuildRequires:  mvn(org.apache.bcel:bcel)
BuildRequires:  mvn(xerces:xercesImpl)

%description
Ant-Contrib supplies conditional builds, iteration, regular expression
properties and additional tasks for Apache Ant.

%prep
%autosetup -n ant-contrib -N
# Normalize the mixed DOS and Unix line endings in the patched files.
sed -i -e 's/\r$//' -e 's/\t/    /g' -e 's/ *$//' -e '$a\' \
    src/java/net/sf/antcontrib/{design/{VisitorImpl,Design},logic/Assert,antserver/commands/SendFileCommand}.java \
    test/resources/{antserver/antservertest,antclipse/antclipsetest,design/designfiles/declarejavax,logic/asserttest}.xml
%autopatch -p1
find . -type f \( -name '*.class' -o -name '*.jar' \) -delete
cp -p %{SOURCE1} pom.xml
cp -p %{SOURCE2} LICENSE-2.0.txt
# The optional network tasks use the obsolete Jayasoft Ivy and Commons
# HttpClient 3 APIs. Keep the task descriptor in sync with the installed classes.
tasks=src/java/net/sf/antcontrib
rm -r "$tasks/net/URLImportTask.java" "$tasks/net/httpclient"
sed -i '/^    <typedef/,$d' "$tasks/antlib.xml"
echo '</antlib>' >> "$tasks/antlib.xml"

# Surefire sets a global basedir property. Nested Ant projects use
# their own build file directory for relative fixture paths.
find test/src -name '*.java' -exec sed -i \
    '/^[[:space:]]*configureProject("test\/resources\//i\        System.clearProperty("basedir");' {} +

%pom_change_dep ant:ant org.apache.ant:ant:any
%pom_add_dep org.apache.bcel:bcel
%pom_add_dep xerces:xercesImpl
%pom_add_dep org.apache.ant:ant-testutil:any:test
%pom_add_dep junit:junit:any:test
%pom_xpath_inject pom:project '
  <build>
    <sourceDirectory>src/java</sourceDirectory>
    <testSourceDirectory>test/src</testSourceDirectory>
    <resources><resource>
      <directory>src/java</directory>
      <excludes><exclude>**/*.java</exclude></excludes>
    </resource></resources>
    <testResources><testResource><directory>test/resources</directory></testResource></testResources>
  </build>'
%pom_add_plugin :maven-surefire-plugin . '
  <configuration>
    <systemPropertyVariables>
      <antcontrib.jar>${project.build.outputDirectory}</antcontrib.jar>
    </systemPropertyVariables>
  </configuration>'
%mvn_file :ant-contrib ant-contrib

%files -f .mfiles
%doc docs/manual
%license docs/LICENSE.txt LICENSE-2.0.txt

%changelog
%autochangelog
