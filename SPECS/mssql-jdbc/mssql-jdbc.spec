# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           mssql-jdbc
Version:        13.6.3
Release:        %autorelease
Summary:        Microsoft JDBC driver for SQL Server
License:        MIT
URL:            https://github.com/microsoft/mssql-jdbc
VCS:            git:https://github.com/microsoft/mssql-jdbc.git
#!RemoteAsset:  sha256:5e9cbb92ce3184ce58551af57472ea978a18e6de97287db24a81afa49c91bae6
Source0:        https://codeload.github.com/microsoft/mssql-jdbc/tar.gz/refs/tags/v%{version}#/mssql-jdbc-v%{version}.tar.gz
Source1:        ReencodeLexer.java
BuildArch:      noarch
BuildSystem:    maven

# Build the Microsoft JDBC driver without the optional Azure SDKs.
Patch0:         2000-omit-optional-azure-providers.patch

BuildOption(build):  -j
BuildOption(build):  -f
BuildOption(build):  --
BuildOption(build):  -Pjre11
BuildOption(build):  -Dmaven.compiler.release=11

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.gson:gson)
BuildRequires:  mvn(org.antlr:antlr4-runtime)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.osgi:org.osgi.service.jdbc)

%description
The Microsoft JDBC driver provides Java applications with access to
SQL Server through the standard JDBC interfaces. It supports SQL Server
authentication, Kerberos, application-provided access tokens, and local
key stores. Automatic Azure identity authentication and Azure Key Vault
integration are not included.

%prep
%setup -q
jdbc=src/main/java/com/microsoft/sqlserver/jdbc
sed -i 's/[[:space:]]*$//' "$jdbc/SQLServerSecurityUtility.java"
%patch -P 0 -p1

# The Azure SDK and MSAL4J are optional integrations.
%pom_remove_dep com.azure:
rm "$jdbc"/{KeyVaultCustomCredentialPolicy,KeyVaultHttpPipelineBuilder,KeyVaultTokenCredential}.java
rm "$jdbc"/{PersistentTokenCacheAccessAspect,ScopeTokenCache,SQLServerMSAL4JUtils}.java
rm "$jdbc"/SQLServerColumnEncryptionAzureKeyVaultProvider.java
%pom_remove_plugin :maven-enforcer-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :jacoco-maven-plugin

# Upstream distributes the generated lexer without SQLServerLexer.g4.
# Re-encode its transition network for the system ANTLR runtime.
antlr=$(xmvn-resolve org.antlr:antlr4-runtime)
mkdir lexer
javac -proc:none -cp "$antlr" -d lexer "$jdbc/SQLServerLexer.java" %{SOURCE1}
antlr_version=$(java -cp "lexer:$antlr" com.microsoft.sqlserver.jdbc.ReencodeLexer "$jdbc/SQLServerLexer.java")
%pom_xpath_set pom:antlr-runtime.version "$antlr_version"

%files -f .mfiles
%doc README.md
%license LICENSE

%changelog
%autochangelog
