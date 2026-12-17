# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           lombok
Version:        1.18.48
Release:        %autorelease
Summary:        Java annotations and compiler integration for code generation
License:        MIT AND BSD-3-Clause
URL:            https://projectlombok.org/
VCS:            git:https://github.com/rzwitserloot/lombok.git
#!RemoteAsset:  sha256:6960dc0674ab8f7f01b0fa94f8a3bce78e16b66f45abc82da8ec8aed098f79e4
Source0:        https://codeload.github.com/rzwitserloot/lombok/tar.gz/refs/tags/v%{version}#/lombok-v%{version}.tar.gz
#!RemoteAsset:  sha256:e89755f310ae1cdb5408b31d667da8ed248a427625cbb7a0844ff3a2e34a0f16
Source1:        https://codeload.github.com/rzwitserloot/lombok.patcher/tar.gz/refs/tags/v0.60#/lombok.patcher-v0.60.tar.gz
#!RemoteAsset:  sha256:5437f2c36243dc9f02d6391a4f23a976db39e93cde5d036bca02a711c1620dc3
Source2:        https://codeload.github.com/rzwitserloot/com.zwitserloot.cmdreader/tar.gz/refs/tags/1.2#/com.zwitserloot.cmdreader-1.2.tar.gz
BuildArch:      noarch
BuildSystem:    maven

# Build the javac processor offline on current JDKs.
Patch0:         2000-javac-processor.patch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-tree)

%description
Lombok supplies Java annotations and an annotation processor for javac.
It implements code generation for constructors, accessors, builders,
logging and other commonly used Java patterns.

%prep
%setup -q -n %{name}-%{version} -a 1 -a 2
%patch -P 0 -p1
# Remove implementations specific to pre-module javac and the Eclipse IDE.
sed -i '/static class JdkBefore9 extends/,/^\t}/d' src/core/lombok/javac/JavacAST.java
sed -i '/private static class JCNoType extends/,/^\t}/d' src/utils/lombok/javac/Javac.java
sed -i '/private static class EclipseWorkspaceLogger/,$d' src/core/lombok/core/debug/ProblemReporter.java
echo '}' >> src/core/lombok/core/debug/ProblemReporter.java
sed 's/@VERSION@/%{version}/g' doc/maven-pom.xml > pom.xml

chmod a-x AUTHORS

%build
cp=$(xmvn-resolve -c org.apache.ant:ant \
    org.ow2.asm:asm org.ow2.asm:asm-commons org.ow2.asm:asm-tree)
mkdir -p build/{spi,lombok-main,stubs,stubsstubs}
# Compile the service registration processor before compiling the javac handlers.
find src/spiProcessor -name '*.java' | sort > build/spi.sources
javac --release 8 -d build/spi @build/spi.sources

# These upstream compatibility stubs are used only at compile time.
find src/stubsstubs -name '*.java' | sort > build/stubsstubs.sources
find src/{stubs,javac-only-stubs} -name '*.java' | sort > build/stubs.sources
javac -source 8 -target 8 -XDignore.symbol.file -d build/stubsstubs @build/stubsstubs.sources
javac -source 8 -target 8 -XDignore.symbol.file -Xbootclasspath/p:build/stubsstubs -d build/stubs @build/stubs.sources

find src/{core,core8,delombok,launch,utils} \
    lombok.patcher-0.60/src/patcher/lombok/patcher/ClassRootFinder.java \
    com.zwitserloot.cmdreader-1.2/src -name '*.java' ! -path '*/eclipse/*' \
    ! -name 'DebugSnapshot*.java' | sort > build/main.sources
javac -source 8 -target 8 -XDignore.symbol.file -Xbootclasspath/p:build/stubs \
    -cp "$cp:build/spi:build/stubsstubs" -processorpath build/spi -processor lombok.spi.SpiProcessor \
    -d build/lombok-main @build/main.sources
main=build/lombok-main
javac --release 9 -Xlint:-module --patch-module "lombok=$main" -d "$main" src/core9/module-info.java
cp src/core/lombok/core/handlers/singulars.txt "$main/lombok/core/handlers/"

# The upstream shadow class loader expects private copies of the ASM classes.
for asm in asm asm-commons asm-tree; do
    file=$(xmvn-resolve "org.ow2.asm:$asm")
    (cd "$main"; jar xf "$file" org/objectweb/asm)
done
cp -p %{_licensedir}/objectweb-asm/LICENSE.txt asm-license.txt
%ant -f buildScripts/compile.ant.xml -Dlombok.version=%{version} -Dpacking.basedirs="$main" dist

%mvn_artifact pom.xml dist/lombok.jar

%files -f .mfiles
%doc README.md AUTHORS
%license LICENSE asm-license.txt com.zwitserloot.cmdreader-1.2/LICENCE

%changelog
%autochangelog
