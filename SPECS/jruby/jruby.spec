# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jruby
Version:        9.3.15.0
Release:        %autorelease
Summary:        Ruby implementation for the Java Virtual Machine
License:        EPL-2.0 AND EPL-1.0 AND Ruby AND MIT AND BSD-2-Clause AND BSD-3-Clause AND Apache-2.0 AND OFL-1.1 AND CC-BY-2.5
URL:            https://github.com/jruby/jruby
VCS:            git:https://github.com/jruby/jruby.git
#!RemoteAsset:  sha256:eac5be5d94e286ac8e979fcd3d33d684a5c951be59e7e4676847b5014df1439b
Source0:        https://codeload.github.com/jruby/jruby/tar.gz/refs/tags/%{version}#/jruby-%{version}.tar.gz
# The gem versions come from lib/pom.rb. RubyGems includes Bundler.
#!RemoteAsset:  sha256:41fad04d44a0b2037601735740acf692497ffab0d705448e242825ba90cd3518
Source1:        https://codeload.github.com/rubygems/rubygems/tar.gz/refs/tags/v3.2.33#/rubygems-v3.2.33.tar.gz
#!RemoteAsset:  sha256:c1d2c09e36e5f3462197a409ea1bbbd3cbf45d220d78ed2a80fc8d1a97f54ac0
Source2:        https://codeload.github.com/ruby/cmath/tar.gz/refs/tags/v1.0.0#/cmath-v1.0.0.tar.gz
#!RemoteAsset:  sha256:e188181de821fd1eda895e00fab3426c656af0a35ccd81036055aeb9abc899cc
Source3:        https://codeload.github.com/ruby/csv/tar.gz/refs/tags/v3.2.5#/csv-v3.2.5.tar.gz
#!RemoteAsset:  sha256:ffddcb33a01ff9cb8fecf2c78750e886ee6366c4740e101d4105b890acea02a6
Source4:        https://codeload.github.com/ruby/e2mmap/tar.gz/a62e5d1de1c8064e79756d749fada7ad7866900e#/e2mmap-a62e5d1de1c8064e79756d749fada7ad7866900e.tar.gz
#!RemoteAsset:  sha256:464425605633e2f397b4d27fe20cfc21843c72fb097ffaea8bee96c607174bbf
Source5:        https://codeload.github.com/ffi/ffi/tar.gz/refs/tags/v1.15.4#/ffi-v1.15.4.tar.gz
#!RemoteAsset:  sha256:0166f079606aac3fded6345c4019a4189aa3bdcc0884e069cc9c859242e03f0c
Source6:        https://codeload.github.com/ruby/fileutils/tar.gz/refs/tags/v1.4.1#/fileutils-v1.4.1.tar.gz
#!RemoteAsset:  sha256:65ebffcba5af78653c39c01212b9e15723c09eedbd1bb4c453c4cae5556c24e9
Source7:        https://codeload.github.com/ruby/forwardable/tar.gz/refs/tags/v1.2.0#/forwardable-v1.2.0.tar.gz
#!RemoteAsset:  sha256:9da92c609efa0c489e9b1d71ec2554b3708afb7f3f0b6635818c7d6eb2def2b6
Source8:        https://codeload.github.com/ruby/ipaddr/tar.gz/refs/tags/v1.2.2#/ipaddr-v1.2.2.tar.gz
#!RemoteAsset:  sha256:e55cf38070aa168c0e119daff7382a6ae9b85bfaee2292d461af34ae2f2e8e71
Source9:        https://codeload.github.com/ruby/irb/tar.gz/refs/tags/v1.0.0#/irb-v1.0.0.tar.gz
#!RemoteAsset:  sha256:bfd1eba5983a1a9ca280685bb31302d41ea3ce43d6e15c92cb9db8a2eef4447f
Source10:       https://codeload.github.com/ruby/io-console/tar.gz/refs/tags/v0.5.9#/io-console-v0.5.9.tar.gz
#!RemoteAsset:  sha256:2851cdbb68c68745141dbde2facad695a5adb53bc841667e59ab005cc0adc493
Source11:       https://codeload.github.com/jruby/jar-dependencies/tar.gz/refs/tags/0.4.1#/jar-dependencies-0.4.1.tar.gz
#!RemoteAsset:  sha256:11e8a3f499c66e7feec1579d6e20ff1563757d3bb842c5f697e4b7665eb3c6bf
Source12:       https://codeload.github.com/jruby/jruby-readline/tar.gz/161e54f5eacadf88ca55593f8b44c40b452697d2#/jruby-readline-161e54f5eacadf88ca55593f8b44c40b452697d2.tar.gz
#!RemoteAsset:  sha256:e0e1a59e229992f5e1b39a23067d3b9954cecc2970a2deeb79ded9467c1a7c11
Source13:       https://codeload.github.com/jruby/jruby-openssl/tar.gz/refs/tags/v0.14.2#/jruby-openssl-v0.14.2.tar.gz
#!RemoteAsset:  sha256:2c36c15571725b5b25a2ccbb10277539b39f17f0a72089b62238cd83b93c2025
Source14:       https://codeload.github.com/ruby/json/tar.gz/refs/tags/v2.5.1#/json-v2.5.1.tar.gz
#!RemoteAsset:  sha256:9976ea6dccc4d21f6c79031b910a191f0b02273eb7a778851fad8c1eeb004d55
Source15:       https://codeload.github.com/ruby/logger/tar.gz/refs/tags/v1.5.1#/logger-v1.5.1.tar.gz
#!RemoteAsset:  sha256:6aade4a736df36ef6e57256f343d84e315d80c492416759989829a1ab11c2851
Source16:       https://codeload.github.com/ruby/matrix/tar.gz/refs/tags/v0.3.0#/matrix-v0.3.0.tar.gz
#!RemoteAsset:  sha256:0631d5ed3541b5f5d3bc2af7ad2d21ae3db64057dad8d132d65d8649f68be234
Source17:       https://codeload.github.com/ruby/mutex_m/tar.gz/refs/tags/v0.1.0#/mutex_m-v0.1.0.tar.gz
#!RemoteAsset:  sha256:b2de44bb09380e7d3ccaa2763054b0c56c22a3e630125deec158e21b1fd2ad86
Source18:       https://codeload.github.com/ruby/ostruct/tar.gz/refs/tags/v0.5.5#/ostruct-v0.5.5.tar.gz
#!RemoteAsset:  sha256:69c0c42ab786aaab85f09ab0f0ecf85e1af12512b1d277f5db7833699a37d968
Source19:       https://codeload.github.com/ruby/prime/tar.gz/d830463603204e20b12f7ecb93c7d50151b53ea5#/prime-d830463603204e20b12f7ecb93c7d50151b53ea5.tar.gz
#!RemoteAsset:  sha256:2ff105c0a54ac0572a8047413473f84b0b96d9fc45f95396f7b5216a03bd31f3
Source20:       https://codeload.github.com/ruby/psych/tar.gz/refs/tags/v3.3.4#/psych-v3.3.4.tar.gz
#!RemoteAsset:  sha256:86e2dfae23e0d46930eed8e0f11bd115046aea79bed78d5d21b2f169cc495a5f
Source21:       https://codeload.github.com/ruby/racc/tar.gz/refs/tags/v1.5.2#/racc-v1.5.2.tar.gz
#!RemoteAsset:  sha256:54955ff8c885a5fbe8881070e7ce12e7eb9188027a57e0d2adc158e4fe50b524
Source22:       https://codeload.github.com/jruby/rake-ant/tar.gz/refs/tags/1.0.4#/rake-ant-1.0.4.tar.gz
#!RemoteAsset:  sha256:86eaf4d9f300858c2f0c868230d496234ed842a04768caf9079bce3c22b4423a
Source23:       https://codeload.github.com/ruby/rdoc/tar.gz/refs/tags/v6.3.3#/rdoc-v6.3.3.tar.gz
#!RemoteAsset:  sha256:23b7a82bf41bcd1201f67e7ca6e795eee1bb76dce94cd7abf411969e39c5c71d
Source24:       https://codeload.github.com/ruby/rexml/tar.gz/refs/tags/v3.2.5#/rexml-v3.2.5.tar.gz
#!RemoteAsset:  sha256:8d9540723cacc910346d864fd39180a3a88f0681a14c5dec0f3b9fd77a073bc5
Source25:       https://codeload.github.com/ruby/rss/tar.gz/c46dd9c57ce86c07cffc06cc7e71a5aab488dd36#/rss-c46dd9c57ce86c07cffc06cc7e71a5aab488dd36.tar.gz
#!RemoteAsset:  sha256:e710613e785cbdf98989919a4a4c12e2a6766c52749d8f5f17c47823f00e7aca
Source26:       https://codeload.github.com/ruby/scanf/tar.gz/refs/tags/v1.0.0#/scanf-v1.0.0.tar.gz
#!RemoteAsset:  sha256:4932b91a391783e7e40348f3349f3b302c01a93872fea95a154424ed51bae1eb
Source27:       https://codeload.github.com/ruby/shell/tar.gz/refs/tags/v0.7#/shell-v0.7.tar.gz
#!RemoteAsset:  sha256:42d04e4cc3f7f1222fbcc59d58c852874327ec3f0eca43cbe6a34ae5e4ba3262
Source28:       https://codeload.github.com/ruby/sync/tar.gz/refs/tags/v0.5.0#/sync-v0.5.0.tar.gz
#!RemoteAsset:  sha256:34273cbcdb58767faa514bf7f8ffc033bfa7a7d62d8de49eb5c6d7b03eb6bd2d
Source29:       https://codeload.github.com/ruby/thwait/tar.gz/refs/tags/v0.1.0#/thwait-v0.1.0.tar.gz
#!RemoteAsset:  sha256:6c95a4a7088085869c06b18a3746178313ec34214f0fc4324df787c681c623f5
Source30:       https://codeload.github.com/ruby/tracer/tar.gz/refs/tags/v0.1.0#/tracer-v0.1.0.tar.gz
#!RemoteAsset:  sha256:25df35c696301deddec8cc929954284fa3dfaa86ad90c0cce2ecc5740c476545
Source31:       https://codeload.github.com/ruby/webrick/tar.gz/refs/tags/v1.7.0#/webrick-v1.7.0.tar.gz
#!RemoteAsset:  sha256:6ca394856a8b49ff1e44393a68d6355e0eb0a691984350e84a8a5a73ec81e06a
Source32:       https://codeload.github.com/ruby/did_you_mean/tar.gz/refs/tags/v1.3.0#/did_you_mean-v1.3.0.tar.gz
#!RemoteAsset:  sha256:ecd6430f8e6f9e8b4be84c54572e5a8f9c0ec194b303c378f923e1e83068826a
Source33:       https://codeload.github.com/ruby/net-telnet/tar.gz/refs/tags/v0.1.1#/net-telnet-v0.1.1.tar.gz
#!RemoteAsset:  sha256:f47f04b76941858527d59939880b2e4e81dde5917d5a5e62b106d37548f7b294
Source34:       https://codeload.github.com/ruby/rake/tar.gz/refs/tags/v12.3.3#/rake-v12.3.3.tar.gz
#!RemoteAsset:  sha256:22cc05f6c74027b0a5f4036fda80598b5dc23f37f6004ec4c870ca1343a56677
Source35:       https://codeload.github.com/ruby/xmlrpc/tar.gz/refs/tags/v0.3.0#/xmlrpc-v0.3.0.tar.gz
Source36:       jruby-stdlib.xml
Source37:       jruby-complete.xml
Source38:       prepare-stdlib.rb
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  mvn(com.github.jnr:jffi)
BuildRequires:  mvn(com.github.jnr:jffi::native:)
BuildRequires:  mvn(com.github.jnr:jnr-constants)
BuildRequires:  mvn(com.github.jnr:jnr-enxio)
BuildRequires:  mvn(com.github.jnr:jnr-ffi)
BuildRequires:  mvn(com.github.jnr:jnr-netdb)
BuildRequires:  mvn(com.github.jnr:jnr-posix)
BuildRequires:  mvn(com.github.jnr:jnr-unixsocket)
BuildRequires:  mvn(com.headius:backport9)
BuildRequires:  mvn(com.headius:invokebinder)
BuildRequires:  mvn(com.headius:options)
BuildRequires:  mvn(com.jcraft:jzlib)
BuildRequires:  mvn(jakarta.annotation:jakarta.annotation-api:3)
BuildRequires:  mvn(jline:jline)
BuildRequires:  mvn(joda-time:joda-time)
BuildRequires:  mvn(me.qmx.jitescript:jitescript)
BuildRequires:  mvn(org.apache.ant:ant)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)
BuildRequires:  mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bctls-jdk18on)
BuildRequires:  mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(org.jruby:dirgra)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.yaml:snakeyaml)

Requires:       mvn(com.github.jnr:jffi::native:)
Requires:       mvn(jline:jline)
Requires:       mvn(org.bouncycastle:bcpkix-jdk18on)
Requires:       mvn(org.bouncycastle:bcprov-jdk18on)
Requires:       mvn(org.bouncycastle:bctls-jdk18on)
Requires:       mvn(org.bouncycastle:bcutil-jdk18on)
Requires:       mvn(org.yaml:snakeyaml)

%description
JRuby implements the Ruby language on the Java virtual machine. It provides
a Ruby interpreter, a compiler and integration with Java libraries.

%prep
%autosetup
# The Ruby POM extension itself requires JRuby. Use the release XML POMs.
rm -rf .mvn
%pom_xpath_remove pom:profiles . core shaded
%pom_xpath_remove pom:repositories
%pom_xpath_remove pom:pluginRepositories
%pom_xpath_remove pom:reporting
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-scm-publish-plugin
%pom_remove_plugin :buildnumber-maven-plugin core
%pom_xpath_inject pom:properties '<jruby.revision>28bea01242</jruby.revision>' core
%pom_change_dep jakarta.annotation:jakarta.annotation-api ::3 core
%pom_remove_dep junit:junit core
%pom_remove_dep org.awaitility:awaitility core
%pom_remove_dep org.slf4j:slf4j-simple core

# Use the native JFFI library from the architecture-specific system RPM.
%pom_xpath_remove "pom:dependency[pom:classifier='native']" core
%pom_remove_plugin :maven-dependency-plugin core
%pom_remove_plugin :copy-rename-maven-plugin shaded
%pom_remove_plugin :maven-source-plugin shaded
%pom_xpath_set pom:createSourcesJar false shaded
%pom_xpath_inject "pom:execution[pom:id='create shaded jar']/pom:configuration" '
  <filters>
    <filter>
      <artifact>*:*</artifact>
      <excludes>
        <exclude>jni/**</exclude>
        <exclude>**/module-info.class</exclude>
      </excludes>
    </filter>
  </filters>' shaded
%pom_xpath_inject pom:manifestEntries "<Class-Path>file:$(xmvn-resolve com.github.jnr:jffi:jar:native:)</Class-Path>" shaded

# Build the standard library and complete bundle without the Ruby POM extension.
mkdir complete
cp -p %{SOURCE36} lib/pom.xml
cp -p %{SOURCE37} complete/pom.xml
cp -p %{SOURCE38} lib/prepare-stdlib.rb
sed -i 's/@VERSION@/%{version}/' lib/pom.xml complete/pom.xml
sed -i "s|@JFFI@|$(xmvn-resolve com.github.jnr:jffi:jar:native:)|" complete/pom.xml
%pom_xpath_inject pom:modules '<module>complete</module>'
for dep in jline:jline org.yaml:snakeyaml org.bouncycastle:{bcprov,bcpkix,bcutil,bctls}-jdk18on; do
    %pom_add_dep "$dep::provided" lib
done

home=lib/src/main/resources/META-INF/jruby.home
stdlib=$home/lib/ruby/stdlib
mkdir -p "$stdlib" "$home/bin" licenses
cp -a lib/ruby/{include,stdlib} "$home/lib/ruby/"
cp -p bin/{gem,jgem,jirb,jirb_swing,jruby.bash,jrubyc,ast} "$home/bin/"
cp -p bin/jruby.bash "$home/bin/jruby"

unpack_gem() {
    local archive=$1 name=$2 version=$3 kind=$4
    local dst=gems/$name
    mkdir -p "$dst" "licenses/$name"
    tar -xf "$archive" --strip-components=1 -C "$dst" \
        --exclude='*.jar' --exclude='*.gem' --exclude='*.class'
    find "$dst" -maxdepth 1 -type f \( -iname 'licen*' -o -name COPYING \
        -o -iname 'mit*' -o -name 'LEGAL*' \) -exec cp -p -t "licenses/$name" {} +
    echo "$name $version $kind" >> gems/list
    if [ "$kind" = default ]; then
        cp -a "$dst/lib/." "$stdlib/"
    else
        mkdir -p "$home/lib/ruby/gems/shared/gems/$name-$version"
        cp -a "$dst/lib" "$home/lib/ruby/gems/shared/gems/$name-$version/"
    fi
}
unpack_gem %{SOURCE1} rubygems-update 3.2.33 default
unpack_gem %{SOURCE2} cmath 1.0.0 default
unpack_gem %{SOURCE3} csv 3.2.5 default
unpack_gem %{SOURCE4} e2mmap 0.1.0 default
unpack_gem %{SOURCE5} ffi 1.15.4 default
unpack_gem %{SOURCE6} fileutils 1.4.1 default
unpack_gem %{SOURCE7} forwardable 1.2.0 default
unpack_gem %{SOURCE8} ipaddr 1.2.2 default
unpack_gem %{SOURCE9} irb 1.0.0 default
unpack_gem %{SOURCE10} io-console 0.5.9 default
unpack_gem %{SOURCE11} jar-dependencies 0.4.1 default
unpack_gem %{SOURCE12} jruby-readline 1.3.7 default
unpack_gem %{SOURCE13} jruby-openssl 0.14.2 default
unpack_gem %{SOURCE14} json 2.5.1 default
unpack_gem %{SOURCE15} logger 1.5.1 default
unpack_gem %{SOURCE16} matrix 0.3.0 default
unpack_gem %{SOURCE17} mutex_m 0.1.0 default
unpack_gem %{SOURCE18} ostruct 0.5.5 default
unpack_gem %{SOURCE19} prime 0.1.0 default
unpack_gem %{SOURCE20} psych 3.3.4 default
unpack_gem %{SOURCE21} racc 1.5.2 default
unpack_gem %{SOURCE22} rake-ant 1.0.4 default
unpack_gem %{SOURCE23} rdoc 6.3.3 default
unpack_gem %{SOURCE24} rexml 3.2.5 default
unpack_gem %{SOURCE25} rss 0.2.7 default
unpack_gem %{SOURCE26} scanf 1.0.0 default
unpack_gem %{SOURCE27} shell 0.7 default
unpack_gem %{SOURCE28} sync 0.5.0 default
unpack_gem %{SOURCE29} thwait 0.1.0 default
unpack_gem %{SOURCE30} tracer 0.1.0 default
unpack_gem %{SOURCE31} webrick 1.7.0 default
unpack_gem %{SOURCE32} did_you_mean 1.3.0 bundled
unpack_gem %{SOURCE33} net-telnet 0.1.1 bundled
unpack_gem %{SOURCE34} rake 12.3.3 bundled
unpack_gem %{SOURCE35} xmlrpc 0.3.0 bundled
cp -a gems/rubygems-update/bundler/lib/. "$stdlib/"
cp -p gems/rubygems-update/bundler/LICENSE.md licenses/rubygems-update/
cp -p "$stdlib/rdoc/generator/template/darkfish/css/fonts.css" licenses/rdoc/
# Preserve notices for the libraries shaded into jruby-core.
cp -a %{_licensedir}/{backport9,dirgra,headius-options,invokebinder,jcodings,jffi,jitescript,joda-time,joni,jzlib,objectweb-asm} licenses/
cp -a %{_licensedir}/jnr-{a64asm,constants,enxio,ffi,netdb,posix,unixsocket,x86asm} licenses/

echo 'bundler 2.2.33 default' >> gems/list
# Use the files in the source archives for the RubyGems inventories.
sed -i -e 's/`git ls-files -z`/Dir.glob("**\/*").join("\\0")/g' \
    -e 's/`git ls-files`/Dir.glob("**\/*").join("\\n")/g' \
    -e 's/%x\[git ls-files -z\]/Dir.glob("**\/*").join("\\0")/g' gems/*/*.gemspec
# The JRuby FFI service replaces the native extension for MRI.
sed -i -e '/^  # Add libffi git files/,/^  s.extensions/d' -e '/^  s.require_paths .*ffi_c/d' gems/ffi/ffi.gemspec

# Current Bouncy Castle represents application tags as ASN1TaggedObject.
sed -i -e 's/if ( obj instanceof ASN1ApplicationSpecific ).*/if ( obj instanceof ASN1TaggedObject \&\& ((ASN1TaggedObject) obj).hasTagClass(BERTags.APPLICATION) ) {/' \
    -e 's/ASN1ApplicationSpecific/ASN1TaggedObject/g' \
    -e 's/appSpecific.getApplicationTag()/appSpecific.getTagNo()/' \
    -e 's/appSpecific.getObject(SEQUENCE)/appSpecific.getBaseUniversal(false, SEQUENCE)/' \
    gems/jruby-openssl/src/main/java/org/jruby/ext/openssl/ASN1.java
# Psych previously compared only the minor version against SnakeYAML 1.21.
sed -i 's/Integer.parseInt(majorMinor\[1\]) < 21/(Integer.parseInt(majorMinor[0]) == 1 \&\& Integer.parseInt(majorMinor[1]) < 21)/' \
    gems/psych/ext/java/org/jruby/ext/psych/PsychLibrary.java
# Supply the explicit loader options required by SnakeYAML 2.
sed -i 's/new ParserImpl(readerFor(context, yaml))/new ParserImpl(readerFor(context, yaml), new org.yaml.snakeyaml.LoaderOptions())/' \
    gems/psych/ext/java/org/jruby/ext/psych/PsychParser.java
# Preserve the lower bound of getHandlerFor in both JSON collection encoders.
sed -i '/ = getHandlerFor(runtime, /s/Handler<IRubyObject>/Handler<? super IRubyObject>/' \
    gems/json/java/src/json/ext/Generator.java

# Load the packaged dependencies without Maven or RubyGems network access.
sed -i "s|^load .*jline.*|require '$(xmvn-resolve jline:jline)'|" "$stdlib/readline.rb"
sed -i "/^require 'jar-dependencies'/,\$ d" "$stdlib/psych_jars.rb"
echo "require '$(xmvn-resolve org.yaml:snakeyaml)'" >> "$stdlib/psych_jars.rb"
sed -i '/^unless ENV_JAVA.*load.jars/,/^end$/d' "$stdlib/jopenssl/load.rb"
for module in bcprov bcutil bcpkix bctls; do
    echo "require '$(xmvn-resolve org.bouncycastle:$module-jdk18on)'" >> libraries.rb
done
sed -i '1r libraries.rb' "$stdlib/jopenssl/load.rb"
rm -f "$stdlib/jruby-openssl.rb" "$stdlib/rubygems_plugin.rb"

%files -f .mfiles
%doc README.md
%license BSDL COPYING LEGAL LICENSE.RUBY licenses

%changelog
%autochangelog
