# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           jruby
Version:        9.4.16.1
Release:        %autorelease
Summary:        Ruby implementation for the Java Virtual Machine
License:        EPL-2.0 AND EPL-1.0 AND Ruby AND MIT AND BSD-2-Clause AND BSD-3-Clause AND Apache-2.0 AND OFL-1.1 AND CC-BY-2.5
URL:            https://github.com/jruby/jruby
VCS:            git:https://github.com/jruby/jruby.git
#!RemoteAsset:  sha256:aa470eb575e0d5e49b494629267380eda794f9cded2d6600b3ea6cd95979616d
Source0:        https://codeload.github.com/jruby/jruby/tar.gz/refs/tags/%{version}#/jruby-%{version}.tar.gz
# Match lib/pom.rb. RubyGems supplies Bundler and JRuby supplies date_core.
#!RemoteAsset:  sha256:6be7a89359fe7fbee1918334f27ac0cce2d761f3261720182df4b9980a27f6cf
Source1:        https://codeload.github.com/rubygems/rubygems/tar.gz/refs/tags/v3.6.3#/rubygems-update-3.6.3.tar.gz
#!RemoteAsset:  sha256:81c2ff9816f65f8d4c4b338c5526d281417a0fcb3d170f19e123fa9f8e1a4e45
Source2:        https://codeload.github.com/ruby/abbrev/tar.gz/refs/tags/v0.1.0#/abbrev-0.1.0.tar.gz
#!RemoteAsset:  sha256:a2fab48106ce23b900205818c47c97615af7f93bb5a2e5cec74df058da2c8e6e
Source3:        https://codeload.github.com/ruby/base64/tar.gz/refs/tags/v0.1.1#/base64-0.1.1.tar.gz
#!RemoteAsset:  sha256:468bcf10cfb27addf0d8d9a2459e7b58a3e6f07001150ccae934532f892944b3
Source4:        https://codeload.github.com/ruby/benchmark/tar.gz/refs/tags/v0.2.0#/benchmark-0.2.0.tar.gz
#!RemoteAsset:  sha256:107c7df4e84376abe16ea1617466c3dae34896f8183be0d514478b50aa217dee
Source5:        https://codeload.github.com/ruby/bigdecimal/tar.gz/refs/tags/v3.1.4#/bigdecimal-3.1.4.tar.gz
#!RemoteAsset:  sha256:0940af6c412802ae2cb447aa3934798e3b90ec129b145e980da212ba6ed1a0cf
Source6:        https://codeload.github.com/ruby/cgi/tar.gz/refs/tags/v0.3.7#/cgi-0.3.7.tar.gz
#!RemoteAsset:  sha256:e188181de821fd1eda895e00fab3426c656af0a35ccd81036055aeb9abc899cc
Source7:        https://codeload.github.com/ruby/csv/tar.gz/refs/tags/v3.2.5#/csv-3.2.5.tar.gz
#!RemoteAsset:  sha256:d703cff089eeb7efd0cd641447dfa660f7fe4b7d41436cce2952e7ad05dd928c
Source8:        https://codeload.github.com/ruby/date/tar.gz/refs/tags/v3.3.3#/date-3.3.3.tar.gz
#!RemoteAsset:  sha256:db1e81c3a0f881a3162f4a023b2452e439b8a2f6904137c078a9471151fd52ff
Source9:        https://codeload.github.com/ruby/debug/tar.gz/refs/tags/v0.2.1#/debug-0.2.1.tar.gz
#!RemoteAsset:  sha256:ac0e5edffad4cbcb082e5e357f73ad9f9d7de9606ffed25ddbd93dda5f87a42b
Source10:       https://codeload.github.com/ruby/delegate/tar.gz/refs/tags/v0.2.0#/delegate-0.2.0.tar.gz
#!RemoteAsset:  sha256:a4dcc67ec1cffbd3a038778d9735da9253628b650ee6175c103679aeacf93df2
Source11:       https://codeload.github.com/ruby/did_you_mean/tar.gz/refs/tags/v1.6.1#/did_you_mean-1.6.1.tar.gz
#!RemoteAsset:  sha256:0c58be0fe36751cf5f4536b5e78c91eb0545a795d21bd143159997572f1dd800
Source12:       https://codeload.github.com/ruby/digest/tar.gz/refs/tags/v3.1.0#/digest-3.1.0.tar.gz
#!RemoteAsset:  sha256:3d3fa67044ef5ebd88884a411143e163093f4155b6e508ad4ddf5a99fbd1e77a
Source13:       https://codeload.github.com/ruby/drb/tar.gz/refs/tags/v2.1.0#/drb-2.1.0.tar.gz
#!RemoteAsset:  sha256:9e0864a6ffa6e3202ff793af5d434894385eb8ad65c4f5cdc1dc174887cca518
Source14:       https://codeload.github.com/ruby/english/tar.gz/refs/tags/v0.7.1#/english-0.7.1.tar.gz
#!RemoteAsset:  sha256:e5c146ba5fdee3a14cc4557b47075e9f89b02fc11c5cb6d5392f30e1bddc3bca
Source15:       https://codeload.github.com/ruby/erb/tar.gz/refs/tags/v4.0.4.1#/erb-4.0.4.1.tar.gz
#!RemoteAsset:  sha256:c5b953497725f8aec4031223dba6b83c85f90e5e0395f90e68ae4eecce6280d5
Source16:       https://codeload.github.com/ruby/error_highlight/tar.gz/refs/tags/v0.3.0#/error_highlight-0.3.0.tar.gz
#!RemoteAsset:  sha256:cb2014002d58f1a6c17bef9568c7f653b32f9951e4f60396895725c2ea2c5c94
Source17:       https://codeload.github.com/ffi/ffi/tar.gz/refs/tags/v1.16.3#/ffi-1.16.3.tar.gz
#!RemoteAsset:  sha256:3c88b601dc5b2ac4b24b3a7b9428b1b57dc4e589409bba7877ff520827d2bf40
Source18:       https://codeload.github.com/ruby/fiddle/tar.gz/refs/tags/v1.1.4#/fiddle-1.1.4.tar.gz
#!RemoteAsset:  sha256:395b1b399031ea0d1d9bb2493848cf8737c0fc6261f5200639b6696ced4e424e
Source19:       https://codeload.github.com/ruby/fileutils/tar.gz/refs/tags/v1.6.0#/fileutils-1.6.0.tar.gz
#!RemoteAsset:  sha256:22e006f8d5acea0e4a5826bce39ba834927faae8b4e3b9297bc0b36c3e3e958c
Source20:       https://codeload.github.com/ruby/find/tar.gz/refs/tags/v0.1.1#/find-0.1.1.tar.gz
#!RemoteAsset:  sha256:23fbf427548a022f7fa9abeb532acf920ea5b74c4db23af9ef1d3f6a1ce310d7
Source21:       https://codeload.github.com/ruby/forwardable/tar.gz/refs/tags/v1.3.2#/forwardable-1.3.2.tar.gz
#!RemoteAsset:  sha256:986de86a3a8eba994a308a80b010aed7095973e610e6812bfccd99b7e303d51b
Source22:       https://codeload.github.com/ruby/getoptlong/tar.gz/refs/tags/v0.1.1#/getoptlong-0.1.1.tar.gz
#!RemoteAsset:  sha256:52642186fac327f5b78fbfdd04c17c3846c53aff003b586a6df0854e0f6eee6e
Source23:       https://codeload.github.com/ruby/io-console/tar.gz/refs/tags/v0.7.2#/io-console-0.7.2.tar.gz
#!RemoteAsset:  sha256:d946710757392013c6d8f976dd1cf287e03f19923460dcbb35d84d395b139481
Source24:       https://codeload.github.com/ruby/io-wait/tar.gz/refs/tags/v0.3.0#/io-wait-0.3.0.tar.gz
#!RemoteAsset:  sha256:eb7a768500d5715a0328fde2feb44375e3c3a383338923a3beb4b503d91aeb9c
Source25:       https://codeload.github.com/ruby/ipaddr/tar.gz/refs/tags/v1.2.4#/ipaddr-1.2.4.tar.gz
#!RemoteAsset:  sha256:7fc18026cc7eb60114558ed0a7665b929bef65ffb84fe03e71efaf998b80fafa
Source26:       https://codeload.github.com/ruby/irb/tar.gz/refs/tags/v1.4.2#/irb-1.4.2.tar.gz
#!RemoteAsset:  sha256:9969b5929e91a500a7237ae1a02236de865b2b2e2744d2f55cbf06dbf614b382
Source27:       https://codeload.github.com/jruby/jar-dependencies/tar.gz/refs/tags/v0.5.4#/jar-dependencies-0.5.4.tar.gz
#!RemoteAsset:  sha256:11e8a3f499c66e7feec1579d6e20ff1563757d3bb842c5f697e4b7665eb3c6bf
Source28:       https://codeload.github.com/jruby/jruby-readline/tar.gz/161e54f5eacadf88ca55593f8b44c40b452697d2#/jruby-readline-1.3.7.tar.gz
#!RemoteAsset:  sha256:b8165fec6597a8a108b4a86a9c0f708ba46cd4a898fb4ee3435f0d50e64efc0a
Source29:       https://codeload.github.com/jruby/jruby-openssl/tar.gz/refs/tags/v0.16.3#/jruby-openssl-0.16.3.tar.gz
#!RemoteAsset:  sha256:9480bc2baf9f162362b54e5a7044a0d3b5955e91f460b521165c02e50ea0a13a
Source30:       https://codeload.github.com/ruby/json/tar.gz/refs/tags/v2.7.1#/json-2.7.1.tar.gz
#!RemoteAsset:  sha256:9976ea6dccc4d21f6c79031b910a191f0b02273eb7a778851fad8c1eeb004d55
Source31:       https://codeload.github.com/ruby/logger/tar.gz/refs/tags/v1.5.1#/logger-1.5.1.tar.gz
#!RemoteAsset:  sha256:025341e5afba826075a162198fb6615d049c1f0087c88d734de1502c1ce58c52
Source32:       https://codeload.github.com/ruby/mutex_m/tar.gz/refs/tags/v0.1.1#/mutex_m-0.1.1.tar.gz
#!RemoteAsset:  sha256:54e4ca8131dc5e105f06f871a8d20e7976053c45003b8cf2c96ac69daeee25ae
Source33:       https://codeload.github.com/ruby/net-http/tar.gz/refs/tags/v0.3.0#/net-http-0.3.0.tar.gz
#!RemoteAsset:  sha256:e86d1e3e0273f1b895237c40ef17fd327f0469b02c0c047e033b39270bb9f9ec
Source34:       https://codeload.github.com/ruby/net-protocol/tar.gz/refs/tags/v0.1.2#/net-protocol-0.1.2.tar.gz
#!RemoteAsset:  sha256:0b35c038b40c73ecd17cd3443dae59a2b70119a044369b0bcf09bc2080589d84
Source35:       https://codeload.github.com/ruby/nkf/tar.gz/refs/tags/v0.2.0#/nkf-0.2.0.tar.gz
#!RemoteAsset:  sha256:47e35d804f58eb0fbdfbc440b554d7f12c21c0b98be06d22a589591138d47e73
Source36:       https://codeload.github.com/ruby/observer/tar.gz/refs/tags/v0.1.1#/observer-0.1.1.tar.gz
#!RemoteAsset:  sha256:33fc1edc1a52eb2bab0b7908980cff8e583163117d8d42154c84e1e77a954e91
Source37:       https://codeload.github.com/ruby/open3/tar.gz/refs/tags/v0.1.2#/open3-0.1.2.tar.gz
#!RemoteAsset:  sha256:efabbec23ff0dc2b25a65c81a45bd6d67dba7206db641609b712ba10674b4f80
Source38:       https://codeload.github.com/ruby/open-uri/tar.gz/refs/tags/v0.3.0#/open-uri-0.3.0.tar.gz
#!RemoteAsset:  sha256:b4eb0d6a5e4496ae35189cf15f87c4d6182418891d6a4ff733c8353ed4067084
Source39:       https://codeload.github.com/ruby/optparse/tar.gz/refs/tags/v0.2.0#/optparse-0.2.0.tar.gz
#!RemoteAsset:  sha256:b2de44bb09380e7d3ccaa2763054b0c56c22a3e630125deec158e21b1fd2ad86
Source40:       https://codeload.github.com/ruby/ostruct/tar.gz/refs/tags/v0.5.5#/ostruct-0.5.5.tar.gz
#!RemoteAsset:  sha256:a3671ca4e9a827858236af00460c94133547be4944af305f4436e4a7fe247d4e
Source41:       https://codeload.github.com/ruby/pp/tar.gz/refs/tags/v0.3.0#/pp-0.3.0.tar.gz
#!RemoteAsset:  sha256:6a254c6a57559428c44615c1b54228d2e5ed771e230dd9951479adb7b4636d0c
Source42:       https://codeload.github.com/ruby/prettyprint/tar.gz/refs/tags/v0.1.1#/prettyprint-0.1.1.tar.gz
#!RemoteAsset:  sha256:5e8d3b60c95c970a4e7b168180248839132b9485f4c7841ece7b8d75b7bec893
Source43:       https://codeload.github.com/ruby/pstore/tar.gz/refs/tags/v0.1.1#/pstore-0.1.1.tar.gz
#!RemoteAsset:  sha256:d5b55ecf0de7764f4dc223a4a6c94d6351d4109e9fb8e56ebae758e8a6960286
Source44:       https://codeload.github.com/ruby/psych/tar.gz/refs/tags/v5.2.3#/psych-5.2.3.tar.gz
#!RemoteAsset:  sha256:a1a2d8eb4167e7d907064e64a20c663fdea754c727d97b5772b3dfa92012a386
Source45:       https://codeload.github.com/ruby/racc/tar.gz/refs/tags/v1.6.0#/racc-1.6.0.tar.gz
#!RemoteAsset:  sha256:bbda418a677debe4923885a1b30fb89979f7fc33a9ef87d90758a5ece93ee42a
Source46:       https://codeload.github.com/jruby/rake-ant/tar.gz/refs/tags/v1.0.6#/rake-ant-1.0.6.tar.gz
#!RemoteAsset:  sha256:226c446ab6e0248957e9835c031d3ae3dfed6ddde005e3659ffb5a1be7aa8241
Source47:       https://codeload.github.com/ruby/rdoc/tar.gz/refs/tags/v6.6.3.1#/rdoc-6.6.3.1.tar.gz
#!RemoteAsset:  sha256:bfb531462d48c60cee68f3e12afeb2b8892a521e3f81ee04c273ba10ad4f303a
Source48:       https://codeload.github.com/ruby/reline/tar.gz/refs/tags/v0.5.12#/reline-0.5.12.tar.gz
#!RemoteAsset:  sha256:35c6fd50cbb811b773efd098c7829a52eb245be07dd7151c4ffad21195b0bd23
Source49:       https://codeload.github.com/ruby/resolv-replace/tar.gz/refs/tags/v0.1.0#/resolv-replace-0.1.0.tar.gz
#!RemoteAsset:  sha256:e0c94913d2235e4b5bc84bb3b5d08db996bccc013f264bb7950c32948e651531
Source50:       https://codeload.github.com/ruby/rinda/tar.gz/refs/tags/v0.1.1#/rinda-0.1.1.tar.gz
#!RemoteAsset:  sha256:e4e9cbcb02ae68903d8fe50391c0a912296511043340c3f5da47e9bbc282938f
Source51:       https://codeload.github.com/ruby/ruby2_keywords/tar.gz/refs/tags/v0.0.5#/ruby2_keywords-0.0.5.tar.gz
#!RemoteAsset:  sha256:c1703b9657d19207433c10f50ccab717560db414ee788f3da541e4a34bfc2c7c
Source52:       https://codeload.github.com/ruby/securerandom/tar.gz/refs/tags/v0.2.0#/securerandom-0.2.0.tar.gz
#!RemoteAsset:  sha256:e7dc251abc771782190355fab8697172d0060664255fdef69ca83766b223fde5
Source53:       https://codeload.github.com/ruby/shellwords/tar.gz/refs/tags/v0.1.0#/shellwords-0.1.0.tar.gz
#!RemoteAsset:  sha256:bce31f13d25585cf6e5c898f164300d9dc23653ff15e7d6686bfa3891a3b787e
Source54:       https://codeload.github.com/ruby/singleton/tar.gz/refs/tags/v0.1.1#/singleton-0.1.1.tar.gz
#!RemoteAsset:  sha256:8b002bc691d95c684c51e40192a27f6d480d16470baa431350f8dc486340a3b1
Source55:       https://codeload.github.com/ruby/stringio/tar.gz/refs/tags/v3.1.5#/stringio-3.1.5.tar.gz
#!RemoteAsset:  sha256:e41a7020d01d8bda017641dc7826eeee809cebbc30362149511d0b984ef00354
Source56:       https://codeload.github.com/ruby/strscan/tar.gz/refs/tags/v3.1.7#/strscan-3.1.7.tar.gz
#!RemoteAsset:  sha256:8dcc64e2318addd6a20371a4b349d83d844b0cc86ba05dc0ef46a2f392a6ea75
Source57:       https://codeload.github.com/ruby/time/tar.gz/refs/tags/v0.2.2#/time-0.2.2.tar.gz
#!RemoteAsset:  sha256:5496bf62a3cfefce9ac923e71329de5af12097d0137e88362548e6d1a16365bc
Source58:       https://codeload.github.com/ruby/timeout/tar.gz/refs/tags/v0.3.2#/timeout-0.3.2.tar.gz
#!RemoteAsset:  sha256:c3fb0c39ad159fe7c03cb24a803fdec57becd5ebd285d2f617d0bf7439ad03c8
Source59:       https://codeload.github.com/ruby/tsort/tar.gz/refs/tags/v0.1.0#/tsort-0.1.0.tar.gz
#!RemoteAsset:  sha256:4b941d34991f21697881adb73c9f6def7cdeca6fb2fe7190ad210872b3441aa2
Source60:       https://codeload.github.com/ruby/un/tar.gz/refs/tags/v0.2.0#/un-0.2.0.tar.gz
#!RemoteAsset:  sha256:4581831274d842e2c0830cffefb6b268e3ae1f75d6a4bc32a15d1689be17dd6a
Source61:       https://codeload.github.com/ruby/uri/tar.gz/refs/tags/v0.12.5#/uri-0.12.5.tar.gz
#!RemoteAsset:  sha256:1e699b65f952e1e11f7cd508e9d3ceeb42ee13eb697dab3f3538095e8dfe5d3c
Source62:       https://codeload.github.com/ruby/weakref/tar.gz/refs/tags/v0.1.1#/weakref-0.1.1.tar.gz
#!RemoteAsset:  sha256:58addbff055d062afc9e392d91d570c32d98885c81f85c19985b544a3478f3f7
Source63:       https://codeload.github.com/ruby/yaml/tar.gz/refs/tags/v0.2.0#/yaml-0.2.0.tar.gz
#!RemoteAsset:  sha256:6e88428e55cc58c574a8e1392212f7bb72cf43cd1a42116de2e6d6ca5ab1f804
Source64:       https://codeload.github.com/ruby/matrix/tar.gz/refs/tags/v0.4.2#/matrix-0.4.2.tar.gz
#!RemoteAsset:  sha256:3a181f162d36a9bc4c6d56d8016559a87d3200ebbf7cbc60e4db7e00348922ab
Source65:       https://codeload.github.com/ruby/net-ftp/tar.gz/refs/tags/v0.3.7#/net-ftp-0.3.7.tar.gz
#!RemoteAsset:  sha256:902ba5ae852182bb1c357ee2d429e11df62c7324a230078aa097a95c5257b04f
Source66:       https://codeload.github.com/ruby/net-imap/tar.gz/refs/tags/v0.6.7#/net-imap-0.6.7.tar.gz
#!RemoteAsset:  sha256:99452e4c7dbfd97930de1594f25b0e76e1f5901280e0b341f9b596f14224c859
Source67:       https://codeload.github.com/ruby/net-pop/tar.gz/refs/tags/v0.1.1#/net-pop-0.1.1.tar.gz
#!RemoteAsset:  sha256:f7064591c8755e2fc7d6cfa04a0a10d79ffd175dbbe63feb1f0e4fa14c32192f
Source68:       https://codeload.github.com/ruby/net-smtp/tar.gz/refs/tags/v0.3.1.1#/net-smtp-0.3.1.1.tar.gz
#!RemoteAsset:  sha256:53dae475a03f65d72e47ee0108b15807b3e3d671f7976e9f78394ed2fc7b8c86
Source69:       https://codeload.github.com/ruby/prime/tar.gz/refs/tags/v0.1.2#/prime-0.1.2.tar.gz
#!RemoteAsset:  sha256:fb71da7b9d4af97383020cdb05f2c151eb6fbb775f1dfc3af7773a2a0f017716
Source70:       https://codeload.github.com/ruby/power_assert/tar.gz/refs/tags/v2.0.1#/power_assert-2.0.1.tar.gz
#!RemoteAsset:  sha256:a39d555a08a3cbd6961a98d0bf222a01018683760664ede3c1610af5ca5de0cc
Source71:       https://codeload.github.com/ruby/rake/tar.gz/refs/tags/v13.0.6#/rake-13.0.6.tar.gz
#!RemoteAsset:  sha256:add549f0b9fbc4013a0002c10aad1c95388145066feea8fe9ddc57fa7349d4c5
Source72:       https://codeload.github.com/ruby/rexml/tar.gz/refs/tags/v3.4.4#/rexml-3.4.4.tar.gz
#!RemoteAsset:  sha256:45e9db44b41205d59b7acdeb5d347fe26852057032b065462247ceb491d17867
Source73:       https://codeload.github.com/ruby/rss/tar.gz/refs/tags/0.3.1#/rss-0.3.1.tar.gz
#!RemoteAsset:  sha256:caf56e11c1c65a36e6da67b50735dcd4a59f0e604e4d7e8c29555f3e3756fc88
Source74:       https://codeload.github.com/test-unit/test-unit/tar.gz/refs/tags/3.5.3#/test-unit-3.5.3.tar.gz
#!RemoteAsset:  sha256:d3018c2e9417594d210ede3483c9f0f799e765f08b7711e1c9c3d8ee5b31239e
Source75:       https://codeload.github.com/byteit101/subspawn/tar.gz/refs/tags/ss-0.1.1#/subspawn-0.1.1.tar.gz
# These two Ruby source distributions contain the generated FFI declarations
# and Minitest gem metadata. Load libfixposix from the system, without the
# precompiled ffi-binary-libfixposix gem.
#!RemoteAsset:  sha256:6ca054df3cc42602f256b281620508fa6c99fa0a78e808ae577fabef43365600
Source76:       https://rubygems.org/gems/ffi-bindings-libfixposix-0.5.1.0.gem
#!RemoteAsset:  sha256:6d2d5bfa301257ef2c2fe8818abeaa0932ed54735c8ed039459cb4f85029ae1b
Source77:       https://rubygems.org/gems/minitest-5.15.0.gem
Source90:       jruby-stdlib.xml
Source91:       jruby-complete.xml
Source92:       prepare-stdlib.rb
# Match the generic control flow graph API in dirgra 0.6.
Patch0:         2000-use-typed-dirgra-edges.patch
BuildArch:      noarch
BuildSystem:    maven
BuildOption(build):  -j
BuildOption(build):  -f

BuildRequires:  java-devel
BuildRequires:  maven-local
BuildRequires:  tar
BuildRequires:  libfixposix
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
BuildRequires:  mvn(org.crac:crac)
BuildRequires:  mvn(org.jruby.jcodings:jcodings)
BuildRequires:  mvn(org.jruby.joni:joni)
BuildRequires:  mvn(org.jruby:dirgra) >= 0.6
BuildRequires:  mvn(org.jruby:jzlib)
BuildRequires:  mvn(org.osgi:org.osgi.core)
BuildRequires:  mvn(org.ow2.asm:asm)
BuildRequires:  mvn(org.ow2.asm:asm-commons)
BuildRequires:  mvn(org.ow2.asm:asm-util)
BuildRequires:  mvn(org.slf4j:slf4j-api)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)
BuildRequires:  mvn(org.snakeyaml:snakeyaml-engine)

Requires:       libfixposix
Requires:       mvn(com.github.jnr:jffi::native:)
Requires:       mvn(jline:jline)
Requires:       mvn(org.bouncycastle:bcpkix-jdk18on)
Requires:       mvn(org.bouncycastle:bcprov-jdk18on)
Requires:       mvn(org.bouncycastle:bctls-jdk18on)
Requires:       mvn(org.bouncycastle:bcutil-jdk18on)
Requires:       mvn(org.snakeyaml:snakeyaml-engine)

%description
JRuby implements the Ruby language on the Java virtual machine. It provides
a Ruby interpreter, a compiler and integration with Java libraries.

%prep
%autosetup -p1
# The Ruby POM extension itself requires JRuby. Use the release XML POMs.
rm -rf .mvn
%pom_xpath_remove pom:profiles . core shaded
%pom_xpath_remove pom:repositories
%pom_xpath_remove pom:pluginRepositories
%pom_xpath_remove pom:reporting
# No deployment to Maven Central from the offline RPM build.
%pom_remove_plugin :central-publishing-maven-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-scm-publish-plugin
%pom_remove_plugin :buildnumber-maven-plugin core
%pom_xpath_inject pom:properties '<jruby.revision>fcb2ffb7c0</jruby.revision>' core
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
cp -p %{SOURCE90} lib/pom.xml
cp -p %{SOURCE91} complete/pom.xml
cp -p %{SOURCE92} lib/prepare-stdlib.rb
sed -i 's/@VERSION@/%{version}/' lib/pom.xml complete/pom.xml
sed -i "s|@JFFI@|$(xmvn-resolve com.github.jnr:jffi:jar:native:)|" complete/pom.xml
%pom_xpath_inject pom:modules '<module>lib</module><module>complete</module>'
for dep in jline:jline org.snakeyaml:snakeyaml-engine org.bouncycastle:{bcprov,bcpkix,bcutil,bctls}-jdk18on; do
    %pom_add_dep "$dep::provided" lib
done

home=lib/src/main/resources/META-INF/jruby.home
stdlib=$home/lib/ruby/stdlib
mkdir -p "$stdlib" "$home/bin" licenses
cp -a lib/ruby/{include,stdlib} "$home/lib/ruby/"
cp -p bin/{gem,jgem,jirb,jirb_swing,jruby.sh,jrubyc,ast} "$home/bin/"
cp -p bin/jruby.sh "$home/bin/jruby"

unpack_gem() {
    local archive=$1 name=$2 version=$3 kind=$4
    local dst=gems/$name
    mkdir -p "$dst" "licenses/$name"
    case "$archive" in
        *.gem)
            cp -p "$archive" "$dst/source.gem"
            tar -xOf "$archive" data.tar.gz | tar -xz -C "$dst"
            ;;
        *)
            tar -xf "$archive" --strip-components=1 -C "$dst" \
                --exclude='*.jar' --exclude='*.gem' --exclude='*.class'
            ;;
    esac
    # Use the Java loaders and the FFI console in the JRuby load path.
    case "$name" in
        io-wait) cp -a "$dst/ext/java/lib" "$dst/" ;;
        strscan) cp -a "$dst/ext/jruby/lib/." "$dst/lib/" ;;
        digest) cp -a "$dst/ext/java/org/jruby/ext/digest/lib/." "$dst/lib/" ;;
        cgi) cp -a "$dst/ext/java/org/jruby/ext/cgi/escape/lib/." "$dst/lib/" ;;
        stringio) mv "$dst/lib/java/stringio.rb" "$dst/lib/" ;;
        io-console)
            # Generate the version loader as in the io-console Rakefile.
            cp -a "$dst/lib/ffi/io/." "$dst/lib/io/"
            printf 'class IO::ConsoleMode\n  VERSION = "%s"\nend\n' "$version" > "$dst/lib/io/console/version.rb"
            ;;
    esac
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
unpack_gem %{SOURCE1} rubygems-update 3.6.3 default
unpack_gem %{SOURCE2} abbrev 0.1.0 default
unpack_gem %{SOURCE3} base64 0.1.1 default
unpack_gem %{SOURCE4} benchmark 0.2.0 default
unpack_gem %{SOURCE5} bigdecimal 3.1.4 default
unpack_gem %{SOURCE6} cgi 0.3.7 default
unpack_gem %{SOURCE7} csv 3.2.5 default
unpack_gem %{SOURCE8} date 3.3.3 default
unpack_gem %{SOURCE9} debug 0.2.1 default
unpack_gem %{SOURCE10} delegate 0.2.0 default
unpack_gem %{SOURCE11} did_you_mean 1.6.1 default
unpack_gem %{SOURCE12} digest 3.1.0 default
unpack_gem %{SOURCE13} drb 2.1.0 default
unpack_gem %{SOURCE14} english 0.7.1 default
unpack_gem %{SOURCE15} erb 4.0.4.1 default
unpack_gem %{SOURCE16} error_highlight 0.3.0 default
unpack_gem %{SOURCE17} ffi 1.16.3 default
unpack_gem %{SOURCE18} fiddle 1.1.4 default
unpack_gem %{SOURCE19} fileutils 1.6.0 default
unpack_gem %{SOURCE20} find 0.1.1 default
unpack_gem %{SOURCE21} forwardable 1.3.2 default
unpack_gem %{SOURCE22} getoptlong 0.1.1 default
unpack_gem %{SOURCE23} io-console 0.7.2 default
unpack_gem %{SOURCE24} io-wait 0.3.0 default
unpack_gem %{SOURCE25} ipaddr 1.2.4 default
unpack_gem %{SOURCE26} irb 1.4.2 default
unpack_gem %{SOURCE27} jar-dependencies 0.5.4 default
unpack_gem %{SOURCE28} jruby-readline 1.3.7 default
unpack_gem %{SOURCE29} jruby-openssl 0.16.3 default
unpack_gem %{SOURCE30} json 2.7.1 default
unpack_gem %{SOURCE31} logger 1.5.1 default
unpack_gem %{SOURCE32} mutex_m 0.1.1 default
unpack_gem %{SOURCE33} net-http 0.3.0 default
unpack_gem %{SOURCE34} net-protocol 0.1.2 default
unpack_gem %{SOURCE35} nkf 0.2.0 default
unpack_gem %{SOURCE36} observer 0.1.1 default
unpack_gem %{SOURCE37} open3 0.1.2 default
unpack_gem %{SOURCE38} open-uri 0.3.0 default
unpack_gem %{SOURCE39} optparse 0.2.0 default
unpack_gem %{SOURCE40} ostruct 0.5.5 default
unpack_gem %{SOURCE41} pp 0.3.0 default
unpack_gem %{SOURCE42} prettyprint 0.1.1 default
unpack_gem %{SOURCE43} pstore 0.1.1 default
unpack_gem %{SOURCE44} psych 5.2.3 default
unpack_gem %{SOURCE45} racc 1.6.0 default
unpack_gem %{SOURCE46} rake-ant 1.0.6 default
unpack_gem %{SOURCE47} rdoc 6.6.3.1 default
unpack_gem %{SOURCE48} reline 0.5.12 default
unpack_gem %{SOURCE49} resolv-replace 0.1.0 default
unpack_gem %{SOURCE50} rinda 0.1.1 default
unpack_gem %{SOURCE51} ruby2_keywords 0.0.5 default
unpack_gem %{SOURCE52} securerandom 0.2.0 default
unpack_gem %{SOURCE53} shellwords 0.1.0 default
unpack_gem %{SOURCE54} singleton 0.1.1 default
unpack_gem %{SOURCE55} stringio 3.1.5 default
unpack_gem %{SOURCE56} strscan 3.1.7 default
unpack_gem %{SOURCE57} time 0.2.2 default
unpack_gem %{SOURCE58} timeout 0.3.2 default
unpack_gem %{SOURCE59} tsort 0.1.0 default
unpack_gem %{SOURCE60} un 0.2.0 default
unpack_gem %{SOURCE61} uri 0.12.5 default
unpack_gem %{SOURCE62} weakref 0.1.1 default
unpack_gem %{SOURCE63} yaml 0.2.0 default
unpack_gem %{SOURCE64} matrix 0.4.2 bundled
unpack_gem %{SOURCE65} net-ftp 0.3.7 bundled
unpack_gem %{SOURCE66} net-imap 0.6.7 bundled
unpack_gem %{SOURCE67} net-pop 0.1.1 bundled
unpack_gem %{SOURCE68} net-smtp 0.3.1.1 bundled
unpack_gem %{SOURCE69} prime 0.1.2 bundled
unpack_gem %{SOURCE70} power_assert 2.0.1 bundled
unpack_gem %{SOURCE71} rake 13.0.6 bundled
unpack_gem %{SOURCE72} rexml 3.4.4 bundled
unpack_gem %{SOURCE73} rss 0.3.1 bundled
unpack_gem %{SOURCE74} test-unit 3.5.3 bundled
unpack_gem %{SOURCE76} ffi-bindings-libfixposix 0.5.1.0 default
unpack_gem %{SOURCE77} minitest 5.15.0 bundled
# JRuby implements date_core in Java and supplies its own loader.
cp -p lib/ruby/stdlib/date.rb "$stdlib/"
tar -xf %{SOURCE75} --strip-components=1 -C gems subspawn-ss-0.1.1/{subspawn,subspawn-posix,LICENSE.EPL-2.0,LICENSE.RUBY}
mkdir -p licenses/subspawn
cp -p gems/LICENSE* licenses/subspawn/
for name in subspawn subspawn-posix; do
    cp -a "gems/$name/lib/." "$stdlib/"
    echo "$name 0.1.1 default" >> gems/list
done
# The source gem loads the native library by its unversioned development
# name. Select the public soname from the runtime package.
sed -i 's/list << "fixposix"/list << "libfixposix.so.4"/' "$stdlib/libfixposix.rb"
cp -a gems/rubygems-update/bundler/lib/. "$stdlib/"
cp -p gems/rubygems-update/bundler/LICENSE.md licenses/rubygems-update/
cp -p "$stdlib/rdoc/generator/template/darkfish/css/fonts.css" licenses/rdoc/
# Preserve notices for the libraries shaded into jruby-core.
cp -a %{_licensedir}/{backport9,crac,dirgra,headius-options,invokebinder,jcodings,jffi,jitescript,joda-time,joni,jzlib,objectweb-asm} licenses/
cp -a %{_licensedir}/jnr-{a64asm,constants,enxio,ffi,netdb,posix,unixsocket,x86asm} licenses/

echo 'bundler 2.6.3 default' >> gems/list
# Use the files in the source archives for the RubyGems inventories.
sed -i -e 's/`git ls-files -z`/Dir.glob("**\/*").join("\\0")/g' \
    -e 's/`git ls-files`/Dir.glob("**\/*").join("\\n")/g' \
    -e 's/%x\[git ls-files -z\]/Dir.glob("**\/*").join("\\0")/g' gems/*/*.gemspec
# The JRuby FFI service replaces the native extension for MRI.
sed -i -e '/^  # Add libffi git files/,/^  s.extensions/d' -e '/^  s.require_paths .*ffi_c/d' gems/ffi/ffi.gemspec

# Load the packaged dependencies without Maven or RubyGems network access.
sed -i "s|^load .*jline.*|require '$(xmvn-resolve jline:jline)'|" "$stdlib/readline.rb"
sed -i "/^require 'jar-dependencies'/,\$ d" "$stdlib/psych_jars.rb"
echo "require '$(xmvn-resolve org.snakeyaml:snakeyaml-engine)'" >> "$stdlib/psych_jars.rb"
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
