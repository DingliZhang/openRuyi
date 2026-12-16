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
VCS:            svn:https://svn.code.sf.net/p/ant-contrib/code/ant-contrib/
#!RemoteAsset:  sha256:5c180feaca2704d914054a1e6b453673cc9b65cfb3da307aff17439a9aa09d6b
Source0:        https://downloads.sourceforge.net/project/ant-contrib/ant-contrib/%{version}/ant-contrib-%{version}-src.tar.bz2
#!RemoteAsset:  sha256:0ebabaca687fc8ed7126b18ab2d4d87e1ed5ae366adaa87f7093758ea20af42f
Source1:        https://maven.aliyun.com/repository/central/ant-contrib/ant-contrib/%{version}/ant-contrib-%{version}.pom
#!RemoteAsset:  sha256:cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30
Source2:        https://www.apache.org/licenses/LICENSE-2.0.txt
BuildArch:      noarch
BuildSystem:    maven

# Resolve BCEL field descriptors before comparing types.
Patch2000:      2000-handle-bcel-type-descriptors.patch
# Resolve AntServer destinations relative to the project directory.
Patch2001:      2001-resolve-antserver-destinations-in-project.patch
# Restore the documented Ant-Contrib assert task.
Patch2003:      2003-restore-documented-assert-task.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8
BuildOption(build):  -Dproject.build.sourceEncoding=UTF-8

BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.bcel:bcel)
BuildRequires:  mvn(xerces:xercesImpl)

%description
Ant-Contrib supplies conditional builds, iteration, regular expression
properties and additional tasks for Apache Ant.

%prep
%autosetup -n ant-contrib -N
# Normalize the mixed DOS and Unix line endings in the patched files.
sed -i -e 's/\r$//' -e 's/\t/    /g' -e 's/ *$//' -e '$a\' \
    src/java/net/sf/antcontrib/{design/{VisitorImpl,Design},logic/Assert,antserver/commands/SendFileCommand}.java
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

%pom_change_dep ant:ant org.apache.ant:ant:any
%pom_add_dep org.apache.bcel:bcel
%pom_add_dep xerces:xercesImpl
%pom_xpath_inject pom:project '
  <build>
    <sourceDirectory>src/java</sourceDirectory>
    <resources><resource>
      <directory>src/java</directory>
      <excludes><exclude>**/*.java</exclude></excludes>
    </resource></resources>
  </build>'
%mvn_file :ant-contrib ant-contrib

%files -f .mfiles
%doc docs/manual
%license docs/LICENSE.txt LICENSE-2.0.txt

%changelog
%autochangelog
