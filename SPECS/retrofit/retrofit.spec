# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond bootstrap 1
%global kotlin_version 2.3.0

Name:           retrofit
Version:        3.0.0
Release:        %autorelease
Summary:        Type-safe HTTP client with support for Moshi
License:        Apache-2.0
URL:            https://github.com/square/retrofit
VCS:            git:https://github.com/square/retrofit.git
#!RemoteAsset:  sha256:8fe4236c3af811e37917f5ccde8090c76598123ec3394353abee0f18d4e7a54b
Source0:        https://codeload.github.com/square/retrofit/tar.gz/refs/tags/%{version}#/%{name}-%{version}.tar.gz
%if %{with bootstrap}
# Keep the bootstrap compiler private to the build directory.
#!RemoteAsset:  sha256:ea16ab1cab29d419bf41b60ecc0e305d449fa661d9c05fbcc5b2a6672505456a
Source1:        https://github.com/JetBrains/kotlin/releases/download/v%{kotlin_version}/kotlin-compiler-%{kotlin_version}.zip
%endif
#!RemoteAsset:  sha256:fc168fa89719888737df53aeac0f4980b3f4ef3e6121e330c366061c996b0680
Source2:        https://maven.aliyun.com/repository/central/com/squareup/retrofit2/retrofit/%{version}/retrofit-%{version}.pom
#!RemoteAsset:  sha256:335675348c595a3c54d3a92b212d366e96f964d1f0db2cbe0eb3b427f74274f4
Source3:        https://maven.aliyun.com/repository/central/com/squareup/retrofit2/converter-moshi/%{version}/converter-moshi-%{version}.pom
BuildArch:      noarch

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(com.squareup.moshi:moshi)
BuildRequires:  mvn(com.squareup.okhttp3:okhttp-jvm)
BuildRequires:  mvn(com.squareup.okio:okio-jvm)
BuildRequires:  mvn(org.codehaus.mojo:animal-sniffer-annotations)
BuildRequires:  mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires:  mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires:  mvn(org.jetbrains:annotations)
%if %{with bootstrap}
BuildRequires:  unzip
%else
BuildRequires:  /usr/bin/kotlinc
%endif

%description
Retrofit converts a Java or Kotlin interface into an HTTP client using
OkHttp. This package includes the Moshi JSON converter.

%prep
%autosetup -n %{name}-%{version}
%if %{with bootstrap}
unzip -q %{SOURCE1} 'kotlinc/lib/*'
%endif

# Select the JVM implementation and keep its versioned dispatch classes.
src=retrofit/src/main/java/retrofit2
sed -i -e '/^import static android\./d' -e '/case "Dalvik":/,/break;/d' "$src/Platform.java"
sed -i '/@TargetApi(24)/,/^  }$/d' "$src/Reflection.java"
sed -i -e '/^import android\./d' -e '/@TargetApi(/d' "$src/"*.java

%build
base=$PWD
%if %{with bootstrap}
compiler=(java -Xmx3g -XX:ActiveProcessorCount=4 -cp "$base/kotlinc/lib/*"
          org.jetbrains.kotlin.cli.jvm.K2JVMCompiler)
%else
compiler=(kotlinc)
%endif
compiler+=(-no-stdlib -no-reflect -jvm-target 1.8 -language-version 2.2)
cp=$(xmvn-resolve -c com.google.code.findbugs:jsr305 com.squareup.moshi:moshi \
    com.squareup.okhttp3:okhttp-jvm com.squareup.okio:okio-jvm \
    org.codehaus.mojo:animal-sniffer-annotations org.jetbrains.kotlin:kotlin-stdlib \
    org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
src=retrofit/src/main
mkdir classes
"${compiler[@]}" -module-name retrofit -classpath "$cp" -d classes "$src/java"
find "$src/java" -name '*.java' ! -name 'AndroidMainExecutor.java' | sort > java.sources
javac --release 8 -cp "$cp:classes" -d classes @java.sources
for release in 14 16; do
    javac --release "$release" -cp "$cp:classes" \
        -d "classes/META-INF/versions/$release" "$src/java$release/retrofit2/DefaultMethodSupport.java"
done
echo 'Multi-Release: true' > manifest
jar cfm retrofit.jar manifest -C classes . -C "$src/resources" .
%mvn_artifact %{SOURCE2} retrofit.jar

find retrofit-converters/moshi/src/main/java -name '*.java' | sort > moshi.sources
javac --release 8 -cp "$cp:retrofit.jar" -d converter @moshi.sources
jar cf converter-moshi.jar -C converter .
%mvn_artifact %{SOURCE3} converter-moshi.jar

%install
%mvn_install

%files -f .mfiles
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
