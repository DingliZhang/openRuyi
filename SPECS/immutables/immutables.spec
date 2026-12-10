# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global maven_central_mirror https://maven.aliyun.com/repository/central

Name:           immutables
Version:        2.9.2
Release:        %autorelease
Summary:        Immutables annotation processor for generated value classes
License:        Apache-2.0
URL:            https://immutables.github.io/
VCS:            git:https://github.com/immutables/immutables.git
#!RemoteAsset:  sha256:ab22487b35ba9ff38db1f58d2f21ec244ccaa8ba4dcba4f177b2be0ee8642099
Source0:        %{maven_central_mirror}/org/immutables/value-annotations/%{version}/value-annotations-%{version}-sources.jar
#!RemoteAsset:  sha256:2ecc81408d495a4eecda43229ceb6aa6cfdfea3de4a41da166e28a4b345c6cc4
Source1:        %{maven_central_mirror}/org/immutables/generator/%{version}/generator-%{version}-sources.jar
#!RemoteAsset:  sha256:4c6a4e86740db3824846ee4963ce99fec65d2f266e3e414b62e61e2b7c3b3a3c
Source2:        %{maven_central_mirror}/org/immutables/mirror/%{version}/mirror-%{version}-sources.jar
#!RemoteAsset:  sha256:4725901131668db560f5d75732a3bab0bca1d2cdb0c746990c472508ef929584
Source3:        %{maven_central_mirror}/org/immutables/metainf/%{version}/metainf-%{version}-sources.jar
#!RemoteAsset:  sha256:3cdb6a8cd7885882a49d8712a80cfb57c917618f7924f510b55466c26c5364e1
Source4:        %{maven_central_mirror}/org/immutables/value-processor/%{version}/value-processor-%{version}-sources.jar
Source5:        LICENSE
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip
BuildRequires:  mvn(com.google.guava:guava)
BuildRequires:  mvn(com.google.code.findbugs:jsr305)
BuildRequires:  mvn(javax.annotation:javax.annotation-api)

%description
Compile-time annotations and the annotation processor used to generate
immutable value classes. The processor modules are built from source and
combined in the org.immutables:value artifact.

%prep
%autosetup -c -T
for spec in \
    'value-annotations %{SOURCE0}' \
    'generator %{SOURCE1}' \
    'mirror %{SOURCE2}' \
    'metainf %{SOURCE3}' \
    'value-processor %{SOURCE4}'; do
    set -- $spec
    install -d "$1"
    (cd "$1" && unzip -q "$2")
done
cp -p %{SOURCE5} LICENSE.txt
python3 - <<'PYIMMUTABLES'
from pathlib import Path

# OBS builds use javac. Remove the optional ECJ compile-time integration;
# the corresponding artifact is optional upstream and is not available here.
p = Path('generator/org/immutables/generator/Compiler.java')
s = p.read_text()
s = s.replace('import org.eclipse.jdt.internal.compiler.apt.model.ElementImpl;\n', '')
start = s.index('    try {\n      // just forcing the loading of class')
end = s.index('    } catch (Throwable ex) {\n    }\n', start) + len('    } catch (Throwable ex) {\n    }\n')
s = s[:start] + s[end:]
p.write_text(s)

p = Path('generator/org/immutables/generator/SourceOrdering.java')
s = p.read_text()
for line in list(s.splitlines(True)):
    if line.startswith('import org.eclipse.jdt.'):
        s = s.replace(line, '')
s = s.replace('''  private static OrderingProvider createProvider() {
    if (Compiler.ECJ.isPresent()) {
      return new EclipseCompilerOrderingProvider();
    }
    return DEFAULT_PROVIDER;
  }
''', '''  private static OrderingProvider createProvider() {
    return DEFAULT_PROVIDER;
  }
''')
start = s.index('  private static class EclipseCompilerOrderingProvider')
end = s.index('  public interface AccessorProvider {', start)
s = s[:start] + s[end:]
p.write_text(s)

p = Path('generator/org/immutables/generator/SourceExtraction.java')
s = p.read_text()
for line in list(s.splitlines(True)):
    if line.startswith('import org.eclipse.jdt.'):
        s = s.replace(line, '')
start = s.index('  private static final class EclipseSourceExtractor implements SourceExtractor {')
end = s.index('  private static final class CompositeExtractor implements SourceExtractor {', start)
s = s[:start] + s[end:]
start = s.index('  private static SourceExtractor createExtractor() {')
end = s.index('  private static final SourceExtractor EXTRACTOR = createExtractor();', start)
s = s[:start] + '''  private static SourceExtractor createExtractor() {
    if (Compiler.JAVAC.isPresent()) {
      return new JavacSourceExtractor();
    }
    return DefaultExtractor.INSTANCE;
  }

''' + s[end:]
start = s.index('  public static String getSuperclassString(TypeElement element) {')
end = s.index('\n  // IDK what would be the appropriate way', start)
s = s[:start] + '''  public static String getSuperclassString(TypeElement element) {
    return element.getSuperclass().toString();
  }
''' + s[end:]
p.write_text(s)
PYIMMUTABLES

%build
GUAVA_JAR=$(find %{_javadir} -type f -name 'guava.jar' | LC_ALL=C sort | head -n 1)
JSR305_JAR=$(find %{_javadir} -type f -name 'jsr305.jar' | LC_ALL=C sort | head -n 1)
JAVAX_ANNOTATION_JAR=$(find %{_javadir} -type f -name 'javax.annotation-api.jar' -o -name 'jakarta.annotation-api.jar' | LC_ALL=C sort | head -n 1)
test -n "$GUAVA_JAR" -a -n "$JSR305_JAR" -a -n "$JAVAX_ANNOTATION_JAR"
JAVAC_EXPORTS='--add-exports jdk.compiler/com.sun.tools.javac.api=ALL-UNNAMED --add-exports jdk.compiler/com.sun.tools.javac.code=ALL-UNNAMED --add-exports jdk.compiler/com.sun.tools.javac.model=ALL-UNNAMED --add-exports jdk.compiler/com.sun.tools.javac.tree=ALL-UNNAMED --add-exports jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED'
compile() {
    name=$1
    shift
    install -d "target/$name-classes"
    find "$name" -name '*.java' ! -name module-info.java | LC_ALL=C sort > "target/$name-sources"
    # shellcheck disable=SC2086
    javac -source 11 -target 11 -encoding UTF-8 -cp "$1" $JAVAC_EXPORTS -d "target/$name-classes" @"target/$name-sources"
}
compile value-annotations "$JAVAX_ANNOTATION_JAR:$JSR305_JAR"
compile generator "$GUAVA_JAR:$JAVAX_ANNOTATION_JAR:$JSR305_JAR"
compile metainf "target/generator-classes:$GUAVA_JAR:$JAVAX_ANNOTATION_JAR:$JSR305_JAR"
compile mirror "target/generator-classes:target/metainf-classes:$GUAVA_JAR:$JAVAX_ANNOTATION_JAR:$JSR305_JAR"
compile value-processor "target/value-annotations-classes:target/generator-classes:target/mirror-classes:target/metainf-classes:$GUAVA_JAR:$JAVAX_ANNOTATION_JAR:$JSR305_JAR"
install -d target/annotations-jar target/processor-jar
cp -a target/value-annotations-classes/. target/annotations-jar/
for module in value-annotations generator mirror metainf value-processor; do
    cp -a "target/$module-classes/." target/processor-jar/
done
for module in value-processor mirror metainf; do
    if [ -d "$module/org" ]; then
        (cd "$module" && find org -type f ! -name '*.java' -exec cp --parents {} "$OLDPWD/target/processor-jar" \;)
    fi
done
install -d target/processor-jar/META-INF/services
echo org.immutables.processor.ProxyProcessor > target/processor-jar/META-INF/services/javax.annotation.processing.Processor
jar --create --file target/value-annotations.jar -C target/annotations-jar .
jar --create --file target/value.jar -C target/processor-jar .
cat > value-annotations.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.immutables</groupId><artifactId>value-annotations</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
cat > value.pom <<'POM'
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion><groupId>org.immutables</groupId><artifactId>value</artifactId><version>%{version}</version><packaging>jar</packaging></project>
POM
%mvn_artifact value-annotations.pom target/value-annotations.jar
%mvn_artifact value.pom target/value.jar

%install
%mvn_install

%check
jar tf target/value.jar | grep -Fx 'org/immutables/processor/ProxyProcessor.class'
jar tf target/value.jar | grep -Fx 'org/immutables/value/processor/Immutables.generator'
jar tf target/value-annotations.jar | grep -Fx 'org/immutables/value/Value$Immutable.class'
install -d target/check-src target/check-gen target/check-classes
cat > target/check-src/Sample.java <<'EOFJAVA'
import org.immutables.value.Value;
@Value.Immutable
public interface Sample {
  String name();
  int count();
}
EOFJAVA
GUAVA_JAR=$(find %{_javadir} -type f -name 'guava.jar' | LC_ALL=C sort | head -n 1)
JSR305_JAR=$(find %{_javadir} -type f -name 'jsr305.jar' | LC_ALL=C sort | head -n 1)
JAVAX_ANNOTATION_JAR=$(find %{_javadir} -type f -name 'javax.annotation-api.jar' -o -name 'jakarta.annotation-api.jar' | LC_ALL=C sort | head -n 1)
# shellcheck disable=SC2086
javac -cp target/value.jar:$GUAVA_JAR:$JSR305_JAR:$JAVAX_ANNOTATION_JAR \
    -processorpath target/value.jar:$GUAVA_JAR:$JSR305_JAR:$JAVAX_ANNOTATION_JAR \
    -s target/check-gen \
    --add-exports jdk.compiler/com.sun.tools.javac.api=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.code=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.model=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.tree=ALL-UNNAMED \
    --add-exports jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED \
    -d target/check-classes target/check-src/Sample.java
test -f target/check-gen/ImmutableSample.java

%files -f .mfiles
%license LICENSE.txt

%changelog
%autochangelog
