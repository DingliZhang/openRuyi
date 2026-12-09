# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           java-diff-utils
Version:        4.16
Release:        %autorelease
Summary:        Java library for computing and applying text differences
License:        Apache-2.0
URL:            https://github.com/java-diff-utils/java-diff-utils
#!RemoteAsset:  sha256:56d78718875ce5a19c71d6f5752e8cafbc1fbc1641cd5baa31a5ab839f27f9fc
Source0:        https://github.com/java-diff-utils/java-diff-utils/archive/refs/tags/java-diff-utils-parent-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  maven-local

%description
Java Diff Utils compares texts, applies patches, and parses and renders
unified diffs. Scala uses it to display differences in the REPL.

%prep
%autosetup -n java-diff-utils-java-diff-utils-parent-%{version}

# The core JAR has no external runtime dependencies.
%pom_remove_parent java-diff-utils
%pom_xpath_inject "pom:project" "<groupId>io.github.java-diff-utils</groupId>" java-diff-utils
%pom_xpath_inject "pom:project" "<version>%{version}</version>" java-diff-utils
%pom_xpath_remove "pom:project/pom:dependencies" java-diff-utils

%build
install -d target/classes/META-INF
find java-diff-utils/src/main/java -type f -name '*.java' -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
install -pm 0644 LICENSE target/classes/META-INF/
cat > target/manifest.mf <<'MANIFEST'
Automatic-Module-Name: io.github.javadiffutils
Bundle-ManifestVersion: 2
Bundle-SymbolicName: io.github.java-diff-utils
Bundle-Version: %{version}.0
Export-Package: com.github.difflib,com.github.difflib.algorithm,
 com.github.difflib.algorithm.myers,com.github.difflib.patch,com.github.difflib.text,
 com.github.difflib.text.deltamerge,com.github.difflib.unifieddiff
Implementation-Version: %{version}
MANIFEST
jar --create --file target/java-diff-utils.jar --manifest target/manifest.mf -C target/classes .
%mvn_artifact java-diff-utils/pom.xml target/java-diff-utils.jar

%install
%mvn_install

%check
cat > target/DiffRoundTrip.java <<'JAVA'
import com.github.difflib.DiffUtils;
import java.util.List;

class DiffRoundTrip {
    public static void main(String[] args) throws Exception {
        var original = List.of("alpha", "beta");
        var revised = List.of("alpha", "gamma", "delta");
        var patch = DiffUtils.diff(original, revised);
        if (!DiffUtils.patch(original, patch).equals(revised)) {
            throw new AssertionError("Unexpected result applying the diff");
        }
    }
}
JAVA
java --class-path target/java-diff-utils.jar target/DiffRoundTrip.java

%files -f .mfiles
%doc README.md CHANGELOG.md
%license LICENSE

%changelog
%autochangelog
