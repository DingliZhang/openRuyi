# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           commons-collections
Version:        3.2.2
Release:        %autorelease
Summary:        Apache Commons Collections
License:        Apache-2.0
URL:            https://commons.apache.org/proper/commons-collections/
#!RemoteAsset:  sha256:a5b5ee16a02edadf7fe637f250217c19878bc6134f15eb55635c48996f6fed1d
Source0:        https://maven.aliyun.com/repository/central/commons-collections/commons-collections/%{version}/commons-collections-%{version}-sources.jar
Source1:        commons-collections.pom
BuildArch:      noarch

BuildRequires:  java-25-openjdk-devel
BuildRequires:  maven-local
BuildRequires:  unzip

%description
Apache Commons Collections built from upstream Java sources for the offline Maven package
repository.

%prep
%autosetup -c -T
unzip -q %{SOURCE0}
if test -f META-INF/LICENSE.txt; then cp -p META-INF/LICENSE.txt LICENSE; elif test -f META-INF/LICENSE; then cp -p META-INF/LICENSE LICENSE; else cp -p META-INF/LICENSE.txt LICENSE; fi

rm -f org/apache/commons/collections/MultiHashMap.java org/apache/commons/collections/MultiMap.java org/apache/commons/collections/map/MultiKeyMap.java org/apache/commons/collections/map/MultiValueMap.java
python3 - <<'PATCH_CC'
p = 'org/apache/commons/collections/MapUtils.java'
lines = open(p).read().splitlines(True)
out = []
i = 0
sigs = [
    '    public static Map multiValueMap(Map map) {',
    '    public static Map multiValueMap(Map map, Class collectionClass) {',
    '    public static Map multiValueMap(Map map, Factory collectionFactory) {',
]
while i < len(lines):
    if any(lines[i].rstrip('\n') == sig for sig in sigs):
        while out and (out[-1].strip().startswith('*') or out[-1].strip().startswith('/**') or out[-1].strip().startswith('*/') or not out[-1].strip()):
            out.pop()
        depth = 0
        started = False
        while i < len(lines):
            depth += lines[i].count('{') - lines[i].count('}')
            if lines[i].count('{'):
                started = True
            i += 1
            if started and depth <= 0:
                break
        continue
    if 'import org.apache.commons.collections.map.MultiValueMap;' not in lines[i]:
        out.append(lines[i])
    i += 1
open(p, 'w').write(''.join(out))
PATCH_CC

%build
install -d target/classes
find org -type f -name '*.java' ! -name module-info.java -print | LC_ALL=C sort > target/sources
javac --release 8 -encoding UTF-8 -d target/classes @target/sources
find . -path './target' -prune -o -type f ! -name '*.java' ! -path './META-INF/MANIFEST.MF' ! -path './META-INF/maven/*' -exec cp --parents {} target/classes \;
jar --create --file target/commons-collections.jar -C target/classes .
%mvn_artifact %{SOURCE1} target/commons-collections.jar

%install
%mvn_install

%check
jar tf target/commons-collections.jar | grep -Fx 'org/apache/commons/collections/MapUtils.class'

%files -f .mfiles
%license LICENSE

%changelog
%autochangelog
