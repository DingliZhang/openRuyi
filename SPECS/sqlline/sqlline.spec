# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           sqlline
Version:        1.12.0
Release:        %autorelease
Summary:        SQL command line shell for JDBC databases
License:        BSD-3-Clause
URL:            https://github.com/julianhyde/sqlline
VCS:            git:https://github.com/julianhyde/sqlline.git
#!RemoteAsset:  sha256:7eeb2bd4423f66db43fd6e6da112455a85c1231af1d73dde8d28158d92eb6355
Source0:        https://codeload.github.com/julianhyde/sqlline/tar.gz/refs/tags/sqlline-%{version}#/sqlline-sqlline-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Dmaven.compiler.release=8

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.jline:jline-builtins)
BuildRequires:  mvn(org.jline:jline-reader)
BuildRequires:  mvn(org.jline:jline-terminal)
BuildRequires:  mvn(org.jline:jline-terminal-jna)
BuildRequires:  mvn(org.jline:jline-terminal-jni)

Requires:       javapackages-tools

%description
SQLLine provides a shell to execute SQL over JDBC. It supports
interactive sessions, scripts, metadata queries and tabular output.

%prep
%autosetup -n sqlline-sqlline-%{version}
%pom_remove_parent
%pom_remove_plugin :docbkx-maven-plugin
%pom_remove_plugin :forbiddenapis
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-dependency-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-assembly-plugin
%pom_change_dep :jline-terminal-jansi :jline-terminal-jni:any

# JLine resolves relative history paths from the working directory.
sed -i '/org.jline.builtins.Commands.history(/,/argsLine.isEmpty()/ {
    /argsLine.isEmpty()/i\          java.nio.file.Paths.get("").toAbsolutePath(),
}' src/main/java/sqlline/Commands.java

%install -a
%jpackage_script sqlline.SqlLine "" "" sqlline/sqlline:jline:jna sqlline

%files -f .mfiles
%doc README.md HOWTO.md
%license LICENSE NOTICE
%{_bindir}/sqlline

%changelog
%autochangelog
