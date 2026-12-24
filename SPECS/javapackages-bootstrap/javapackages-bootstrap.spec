# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global jpb_java_home   %{_prefix}/lib64/jvm/default-java
%global filtering_version 3.5.1
%global jpb_home        %{_datadir}/javapackages-bootstrap
%global jpb_metadata    %{jpb_home}/maven-metadata
%global jpb_bin         %{_libexecdir}/javapackages-bootstrap
%global jpb_config      %{_sysconfdir}/java/javapackages-bootstrap
%global fedora_lookaside https://src.fedoraproject.org/repo/pkgs/javapackages-bootstrap

# The bootstrap JARs are private. Record bundled components for RPM auditing.
%global __requires_exclude ^%{jpb_java_home}/
%global _local_file_attrs jpb_bundle
%global __jpb_bundle_path ^%{jpb_metadata}/javapackages-bootstrap\.xml$
%define __jpb_bundle_provides %{__cat} %{_builddir}/%{buildsubdir}/bundled-provides.txt

Name:           javapackages-bootstrap
Version:        1.28.0
Release:        %autorelease
Summary:        Source bootstrap for the Java RPM build toolchain
# See PACKAGE-LICENSING for the license of each bundled component.
License:        Apache-1.1 AND Apache-2.0 AND (Apache-2.0 OR EPL-2.0) AND (Apache-2.0 OR LGPL-2.0-or-later) AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0 AND CPL-1.0 AND EPL-1.0 AND EPL-2.0 AND (EPL-2.0 OR GPL-2.0-only WITH Classpath-exception-2.0) AND LicenseRef-openRuyi-Public-Domain AND MIT AND Plexus AND SMLNJ AND Saxpath AND xpp
URL:            https://github.com/fedora-java/javapackages-bootstrap
#!RemoteAsset:  sha256:7ccdb1b9b1b9dea0ee58cc07e0babf6088b3e01fe5a9307c20936f41e3aec61f
Source0:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.zst
Source1:        PACKAGE-LICENSING

# Fedora's published 1.28.0 source archives. The project descriptors in Source0
# identify upstream repositories and revisions. Each archive is pinned here.
#!RemoteAsset:  sha256:16a606daa5bad430863f57b55d093561f2c91d0d9d613c8a55bc6dbf499d75c3
Source2:        %{fedora_lookaside}/ant.tar.zst/sha512/cbc80b865c9a6eaa7a49facfce54bd5b60438368f8a5b8d11900d3e47bb7287ba73c2cd109b857c9f0462c61add8b93c41c089386df2713fae5a93c86fc1b7fa/ant.tar.zst
#!RemoteAsset:  sha256:b7745e7b47ee1bab448cc6ab83f4808a1936c93c2904b679f83bb34f257793ba
Source3:        %{fedora_lookaside}/aopalliance.tar.zst/sha512/f165a90fe028cb7adaffef12472d41ac4d32382f34adb8180d24e1d279b7133fb6e593754765f6f8671f849c90899b7add5d4d5b7363c3bf82669a998cac7a60/aopalliance.tar.zst
#!RemoteAsset:  sha256:75e25511bfd5cc0b743eac480ff0595be0300fb3e69fba3073d55691cf40aaec
Source4:        %{fedora_lookaside}/apache-pom.tar.zst/sha512/f7ef38eabba904ff213b03890886b47dfced43c51bdb267e563328f0e2f46459435d16b4b1719bd1aa6bd82bf3ec2b3a6d427035cb5c9a073cf0c5e0420953ea/apache-pom.tar.zst
#!RemoteAsset:  sha256:5d5a349e669b512dfe7379ab6701699ae8abb83510cbc431bd957c7d980c7eee
Source5:        %{fedora_lookaside}/apiguardian.tar.zst/sha512/694d377fb023139a6f3d52475423de931beb2a96410ad22db6dd9cc56612a9649da69293102c09a1863cd395ca91b1a77f0e46a222e6ceebb2144255826349e7/apiguardian.tar.zst
#!RemoteAsset:  sha256:4270adbc10bcb9047044a7f250fa52573757283b37adf08bd24bbdc82dcf3355
Source6:        %{fedora_lookaside}/asm.tar.zst/sha512/4ef43621b9020af9d97adabba7aec209330e9d527171cd01f615972d815c0989a422613a7d73fac8afb0a77dd16c62f8cea24e91ca73e6e602d28c548f59b45f/asm.tar.zst
#!RemoteAsset:  sha256:f7716285efc9c6100e80f23c1f0f4a23c6a4a6ac50f7f69e4be4355340edc612
Source7:        %{fedora_lookaside}/assertj-core.tar.zst/sha512/3594970f3eb7bab84bcd0f2353337843a32c42e30391e8b36224c31cbde59275b99f937cee407080002cc941549817067efea4cf0b3511bac2f45f30df118c09/assertj-core.tar.zst
#!RemoteAsset:  sha256:0b72aa8a0b3cfa8173f245377b3f1c7e7de7324fb0f51d3566af491e1055ebd8
Source8:        %{fedora_lookaside}/bnd.tar.zst/sha512/3b76b39dd51e22ed4b8de1994db1e1daed7ecd618d382bff8194c2b7cf341c4dc598c7cf77dd019126f981b465fc7e30661b2522b98ad02c7122e11980b95dcd/bnd.tar.zst
#!RemoteAsset:  sha256:92c22f984e3435790f813f248cba7d96310d18cdfaba296ebf20f8f01ada5809
Source9:        %{fedora_lookaside}/build-helper-maven-plugin.tar.zst/sha512/a22e610bc84547ad11ebf8baaf1a85a1499aceb71ac67657c8c6862a04d31e7b665dbea2512b61684d01253c5b4aa49b6a07d18c67b87a13856e79eb72f78f9f/build-helper-maven-plugin.tar.zst
#!RemoteAsset:  sha256:01fb68888be09725e39f75458f853af28f6b6d2874b9463c63dfa8c57f7f61b6
Source10:       %{fedora_lookaside}/byte-buddy.tar.zst/sha512/f96be122c409cbfe7258bb95e0571459e3082ad545cd6021bf29d3010491477749955b2cafb0c5187e35b1f9ff7c241334bd7e2d40518a283d9f0198063f0780/byte-buddy.tar.zst
#!RemoteAsset:  sha256:2756dfc753b9bb3be99e30e813b9fb684a9e056fd759a08a3ac3b5ffbe6654be
Source11:       %{fedora_lookaside}/cdi.tar.zst/sha512/a374c4c474e8308bcea64f05096bd84e8650184ca0646318d0de48bfb83396a7a7edcaf0174c94ecbd397d67eff8f679f5ece6595c360b491c20fc38d80cbcaa/cdi.tar.zst
#!RemoteAsset:  sha256:5b85cd7a02dc25a1d1a29cade79e65ed7a8f895d1ed222e5c84c5068de9a1843
Source12:       %{fedora_lookaside}/chhorz-javadoc-parser.tar.zst/sha512/ca549ab2b4adcec576712f0561e1ed33844abd97c882a663924c1c4398fc9df5554e747d10bbf9ebf43a0ff5253a8f1e533ffb0dd2cda696212751c90c292ee9/chhorz-javadoc-parser.tar.zst
#!RemoteAsset:  sha256:9aa3def9d3c7529e9601d7c2b93fe43f376a14419b60f99454ccaf0387f7a740
Source13:       %{fedora_lookaside}/common-annotations-api.tar.zst/sha512/3d97aa7f93515c6e741ebcddc746231990a1996af3ba8a0a88c07c1eb2fba43f3f8abf0c26d3bf79c8d355dcf08eff7ff3a99a5f1ee3cbe5b347f73cd77bf3fe/common-annotations-api.tar.zst
#!RemoteAsset:  sha256:f9ffe140d33fb39c572fe562fa14e0b69f9a9406fa0a51e8112b00c7b2b6ff0f
Source14:       %{fedora_lookaside}/commons-beanutils.tar.zst/sha512/c6179ad70aaa777a0ecfa28cea65ff9b13e9118598eafdc25381782c43ad81d9bd8a98d86b1a74b36cef01983fee8aca2ea04ff18e1802e49bfe344ec53af673/commons-beanutils.tar.zst
#!RemoteAsset:  sha256:01bcf8861f9620fd6ea21be0edd5611a099cbf072c12c2ed7a2bba3b51dcd8f6
Source15:       %{fedora_lookaside}/commons-cli.tar.zst/sha512/804ce8173d346fc14773a99542ef2697a75201921b43dfc9e415ad8a7799e72b1ca06ba4a20a557274630f32a3bf12b124b7cd45d6b9242c16e7a34f32fc090a/commons-cli.tar.zst
#!RemoteAsset:  sha256:e2f5437ff0a5da6ef303dec97f753c98d46afb089a21f3b5ed1e59eedb30e2c1
Source16:       %{fedora_lookaside}/commons-codec.tar.zst/sha512/f8ec995f4af32d9d038886225b7041f07a8261fdc6b1b0e14a0ba8d8d1519076a280ba6f12bfa5fb402283533776b950885a89f819e206c92d4e5b23d77e86c2/commons-codec.tar.zst
#!RemoteAsset:  sha256:d9368efa359ce0f1616ce472a7c161875acde70f686cafb7b0a255fe80cfc42b
Source17:       %{fedora_lookaside}/commons-collections.tar.zst/sha512/cd7be902e8c3a86e65ec75ab1923a8f3f8a22b383a5b2acdcf7a4eae9a1b2f2e294ff918f36fd50d35c7f63a539a70286e78e12636208a3d2deacc55c57713af/commons-collections.tar.zst
#!RemoteAsset:  sha256:59e36cb6fdfd42d395dcf6e3f4e09999364d3235838ce0f531e90b0b1796007c
Source18:       %{fedora_lookaside}/commons-compress.tar.zst/sha512/3a3ea14ca60c146f9ac7a58cd6c76e84aa5da81e9734a0f7ac61c608bb3524d720340fa3d5ec22dd046448725417d6f6eddce4814171d600413d2322532da938/commons-compress.tar.zst
#!RemoteAsset:  sha256:224e975040188cbff025b40d8e6583bf63cf52cccc741367263862ab5cdc9ec6
Source19:       %{fedora_lookaside}/commons-io.tar.zst/sha512/14160938123894fc7e08211fbb7ef657971e479cd448050d101cd89a506b004f78f4e74cebe5520635123eecb395d9bb41903b37891fcb581e293a51e7597845/commons-io.tar.zst
#!RemoteAsset:  sha256:b62b116060555a4ad55092f9997f1745e2884142bd1f4c6aebd9372d69ceb19e
Source20:       %{fedora_lookaside}/commons-jxpath.tar.zst/sha512/2e0a9dc9c37bd12f9c949ede02c871711e92919e13cc55b0f473b16c2353641b0186fcdc579cb6544c75e10e0f28bdd324b6ff84fc4c5ee642ab2a84902c282b/commons-jxpath.tar.zst
#!RemoteAsset:  sha256:99731709067052d49b78a01366d838371f32c64e265f873c1790ca4905d16803
Source21:       %{fedora_lookaside}/commons-lang.tar.zst/sha512/a7bfd6630a47dcd2e3d97bd52aa19a2f93f6b6a2146fc2254966106ec6bc31bdf979cc154ab9f3049800acd3445d2019a02629bbddccda98207eba80291941a4/commons-lang.tar.zst
#!RemoteAsset:  sha256:045d3de9a1516bff40f2918179e8c9e213261303a8cfdf734bc220221226db52
Source22:       %{fedora_lookaside}/commons-logging.tar.zst/sha512/1fa62117a3ef49d1647de36213b4b12a2256a0557bcb6557203b2141afb7b1d64fd8f65135af3b6bc335011f22db43b62d560d75b6bb0b3e64e75ae543ef2dc2/commons-logging.tar.zst
#!RemoteAsset:  sha256:40541612ee7bbbbcd31121f0910dc9b603ac8f65af8d8a099a9bece038a2e68b
Source23:       %{fedora_lookaside}/commons-parent-pom.tar.zst/sha512/a5d98af50c3421fe2c9c70bfd10400295953dad94898e2d811e1b2e6e0bda831820856c1ed52b14785c82dece0edd1d039b798308c3f9c692415ea5445042c89/commons-parent-pom.tar.zst
#!RemoteAsset:  sha256:a06bf253ac542ff609b8f171c17a96736b91828b81701a94e3071f1c1416c86a
Source24:       %{fedora_lookaside}/cup.tar.zst/sha512/808fe0bad472c8a5783f54d5eddd2d39560e4a8478f5ec9e1e9286b920b3efbd14dc25676112f9d79739307c98d545cad7c2429f182b319cba12924b2925c7b6/cup.tar.zst
#!RemoteAsset:  sha256:a570bf6d54da92527597fa3aa88c3ea5cd00fb95887d7f2f2a0260e5b8c03f71
Source25:       %{fedora_lookaside}/disruptor.tar.zst/sha512/de61fb813056d911708acfd3cc0ff1a14008d5d401c9ea5c760b670c72f56e612f467615c3ed556faf81badb593e52a6f13eccdeef372556c794a99574bad39f/disruptor.tar.zst
#!RemoteAsset:  sha256:3f65123706cb2d8d1c520d08994870bffaa46f1b68420a308b349e0c00fce3d0
Source26:       %{fedora_lookaside}/dola-gleaner.tar.zst/sha512/794eeedc48b299d0fa6a0a548dfc090b4d3ce61a543eda87e0a0247ce6343ebaef39abfae7217afc9a864b4d8fd62ff3b51674c2f70b735a0a3b582b4f8aeff8/dola-gleaner.tar.zst
#!RemoteAsset:  sha256:9dab3857f2b75904d42dc4e5801ea4bfe317c53b56145e3435b5fec6d02699b3
Source27:       %{fedora_lookaside}/dola-transformer.tar.zst/sha512/0d9cc9789dcc1cf3dc9d0e3a095ac11fc653484855439bd88f3c756c5367f7e92c7eb51f4dda95b70340a611ab7b7102c41936d9b5f4865cb6f81f721ed6560e/dola-transformer.tar.zst
#!RemoteAsset:  sha256:57625a121c5f234247c54205308580369cee56c786902d6924946eea2b376856
Source28:       %{fedora_lookaside}/dola.tar.zst/sha512/e72db9cf67c727d01c07c231c3899133bfb5a16bcf589ae425f61fc185e306771c4bbb4055b4b9ae6f026306c22ac1ce8d4ce45bc0e25e7092c71a8cdbd40e58/dola.tar.zst
#!RemoteAsset:  sha256:f12ce2e824676ebce6f94118e112e00b2e370b864cab0cf5670d332d9659c697
Source29:       %{fedora_lookaside}/easymock.tar.zst/sha512/551af44255cde47f71091623d117a1156e46945cd6d63cca5cbaf4ae977e64f28de6da873f1b233d5193aab902e70c4f5b8b4afa3cf615155aac1a0a54c69f1b/easymock.tar.zst
#!RemoteAsset:  sha256:dc87d8c864d2373857fafcc087c05793f5654dcc1d29b097a7ef5b6771152552
Source30:       %{fedora_lookaside}/felix-parent-pom.tar.zst/sha512/e05381b0a3888077185f2ad5054e2a38b5b815dab75745476c624828cec18f6fa8d4a91f656cac5b119dbeabd769ddd8eb2183f4e8867dad4c45c141a21109a1/felix-parent-pom.tar.zst
#!RemoteAsset:  sha256:7f1c7d916ae3d0b95d1f7847d40c0489bee1e307987140ef330e8fa3237ed83e
Source31:       %{fedora_lookaside}/felix-utils.tar.zst/sha512/52a35833324f4a6d6e87121467fc840eedd5d3fa97b6c02f923ebbd88d30c1f2f7ff7123967ce95ca0a3d8e73aea0842b334906fab43b2f9c8e6f62e34b500c4/felix-utils.tar.zst
#!RemoteAsset:  sha256:134e1e22f0b3e363bb1b957678ff180aae2236fe92df5eac6337491434787ab0
Source32:       %{fedora_lookaside}/fusesource-pom.tar.zst/sha512/52c0f76122f720a96d4c44e914cecdfd94925f077692e2365f717d4ed2433c985b81c7cd6a442747860c94a6239cbc4763a36ceb42c3c9586101096bc2f2c464/fusesource-pom.tar.zst
#!RemoteAsset:  sha256:ff8e32df8269e2e569795fbecef5010381dd4e182317ec4b5b7dd5e5072ec3ca
Source33:       %{fedora_lookaside}/gson.tar.zst/sha512/eb6bb54b7c131ba93b7c2827ffe39b50b5ae268464c62e590cbee5eb74a414431683d3e14f16f7722edc5a647f948e78e29141b16ff564086934211f8bf01c11/gson.tar.zst
#!RemoteAsset:  sha256:ed4bfcb56bfccaa75210ae59c0e06611e197d1c217b6530ed11774db5b2fb347
Source34:       %{fedora_lookaside}/guava.tar.zst/sha512/f83283935692d24ee33778faed7d43f1327d3b7229fbbf36d60318b578364d60949b76f366722235320510db5b4774ee14aeb620e18d0d578683ca98b9057de1/guava.tar.zst
#!RemoteAsset:  sha256:0ee011ab9a26e8d5213090752fd15f7521310bcfba414c6d7e4e5041416398d7
Source35:       %{fedora_lookaside}/guice.tar.zst/sha512/b8c21ba4669faff2b43c16b1dec00e163c7e926b6804196bc6b7bc020cd2b49db2d21e9cd4de7aa2680293e0af85be54b293eb4a3d461494a6ddce0601cf444e/guice.tar.zst
#!RemoteAsset:  sha256:ce2e7772e1a5ef7ea01248415796fd66ef6886d24f4fc15fd599052cb427e89f
Source36:       %{fedora_lookaside}/hamcrest.tar.zst/sha512/392f33d93c8e5c8f71c0a4649b8a620077f9da7c23417f76cef194b6c7db939ffd29bae691c8a94e46e2afa2932a002a8b47c9eb552258a483768eb745af7f93/hamcrest.tar.zst
#!RemoteAsset:  sha256:cd16dab6a103cef29ba6b7feea2d966f3155d496ebebdc6572427c2e6204e08d
Source37:       %{fedora_lookaside}/httpcomponents-client.tar.zst/sha512/4096a50227c814ce6bbd06b080ab26ce2e5abed2597752049e6a8a7658bc2eec3c49953da0e5995c28edc8a2c022ffe9683d1b9a4fa0861f46674f60a5bbcce5/httpcomponents-client.tar.zst
#!RemoteAsset:  sha256:c1b94c37071626a39f38305aa95f31f18a7374501ebcae2a0eb75339bddb6bd8
Source38:       %{fedora_lookaside}/httpcomponents-core.tar.zst/sha512/84d9f8c6f9da566bd73e6c2d1349ac359d4f9baaee29664a2ca383189441055540df762af02000f5a89100a7c9ae175618c68980646efb251ff378a6fed55237/httpcomponents-core.tar.zst
#!RemoteAsset:  sha256:7830e1347583e7b7b06a88500c3bd87c75273bac63776958d5bf92e803b9e294
Source39:       %{fedora_lookaside}/httpcomponents-parent-pom.tar.zst/sha512/825aeb542c6efcaec175fc94ddc299e7e9b9b49b122e70c98b6f1da551ecc6eba36862cba8a28db2ad8eb6b56ec985142e33ac5a4b21039a141eb10514d57751/httpcomponents-parent-pom.tar.zst
#!RemoteAsset:  sha256:2440dceb86ce48f4fc462a3df40df1ecd010329312e8090d9b7bf2fc35bfa9af
Source40:       %{fedora_lookaside}/injection-api.tar.zst/sha512/fbd734c5f652145b14b1d7736de181a1eb113f149e6dc664ad8de87bb306ae0ab534e79f9a65c754ac3c50999a68113474721c7e3e825bdddf5aa66be8fd617a/injection-api.tar.zst
#!RemoteAsset:  sha256:93a55743fb12fcd69aff79f3a2fb9f1d2dfc1000be19cf545d5fa0ca9c3bb936
Source41:       %{fedora_lookaside}/jaf-api.tar.zst/sha512/7c9ed87dced85e94b258377ec5f3b8ee7bf2dbb50b4a416f988509ec7b9b8322503ec3035e4f2aff6b8b120f6a1929f94c0ca904a1121b4098ceb6ae8b5c0d51/jaf-api.tar.zst
#!RemoteAsset:  sha256:d7f3886fde937ade724796a9d5690ac08b4a3a490387668585e70f0793ff83fa
Source42:       %{fedora_lookaside}/jansi.tar.zst/sha512/fb0c49496fd3f1ec493ffa5e24fd9da951c6b4af0e3193274338e2993ec77e03835db845b2d25cec899d5acd77f93ab19f7bc4667b9b0c4213376f267f99da7e/jansi.tar.zst
#!RemoteAsset:  sha256:50923c7fc800be167faa7023c4515ca496455dedc81ef628e0818b5c3e167883
Source43:       %{fedora_lookaside}/javacc-maven-plugin.tar.zst/sha512/38a1c8db6371548d74c5292893564fa1ae633e3c4e5250bd322af6c4beeaf53d3f1622d68f32c8b39aa9724b3cd332859263b850bc7aea20b4ec39208b3df898/javacc-maven-plugin.tar.zst
#!RemoteAsset:  sha256:ec5bbfff6ce83210a76f1f1215751ce889a8b32c5eed290c374bf10581784cb8
Source44:       %{fedora_lookaside}/javacc.tar.zst/sha512/5828b289766c10599f74fd03855b2758ee31490ff1521f86550b8a38bdfd811a40122a6460f71f1679bcd6711181ca342c6c9b2e8e650232f490b527b585101f/javacc.tar.zst
#!RemoteAsset:  sha256:8639a32f7400452a5009c2820d9c94c59656a3eaf34f70b9e9650cf5b98acb33
Source45:       %{fedora_lookaside}/javaparser.tar.zst/sha512/5ae52d88595cea1079dbb6c43c39a8ded1bb95bb750750135069e092256e84adf1aa683675b62348947d112338b22d66bf220bdf6ce4307e8ca5da529dd5a8f1/javaparser.tar.zst
#!RemoteAsset:  sha256:3a829cb3f5824922fb42c5e7215c19fde45d054984e79c1d739aa9292c51dc99
Source46:       %{fedora_lookaside}/jcommander.tar.zst/sha512/5bbe68f29f4a588717b35e2cdec77f6963a99ddcbbe009cef289bdfb4ad81bc5ea6118a31bd6f7c6d69ee72cf77d6e19fe7151c09fc3bac57fb237e89913775c/jcommander.tar.zst
#!RemoteAsset:  sha256:034221d8db39b01ac0a8245faafa9681868098981ec4cee0f2493fd4878f98d5
Source47:       %{fedora_lookaside}/jctools.tar.zst/sha512/ffa70a2506dbb096c48aac343d64f622c8c2d07a27a1d79e39fd5c924e578903da287487d3cfb234123edbd4ef906474027bfd0d9a82f5f0c01476475ceb2c82/jctools.tar.zst
#!RemoteAsset:  sha256:a34e5a168d8e590189592b1f6fedf57f3b23255b89bc9f948074fca378adb973
Source48:       %{fedora_lookaside}/jdom.tar.zst/sha512/d2f57d245dde153cbefd0643b1fb3164cac3eb867e5b2fc8413fad448dc3c8607e8c5307d909c2d41b0ee0e89424895cd538c4f10843ff1384061c7831619865/jdom.tar.zst
#!RemoteAsset:  sha256:b0f93312ad743cd681ab4fac9e559da871446ddd22a594dee872eec148926c99
Source49:       %{fedora_lookaside}/jdom2.tar.zst/sha512/0c43d5fcf7bcad52df1e3d3fac50d11f9bfcc13c5ec44dd6599eb1bec098016cf629cbdee6e2c2adb2391bf3ac9ba3bab6d7cacf7dd6b30f3f6b376889f85048/jdom2.tar.zst
#!RemoteAsset:  sha256:c8ac2d2c4b3cfb065ab72a366a33d82d98d1e8ee8027c4bdccbb3841450521a5
Source50:       %{fedora_lookaside}/jflex.tar.zst/sha512/4028ef4bd022ee1e3035e6baa6aa85e0098d69b54719d18f970c40a9e183757bf6c7190671ac391bc0ab0854090f17ad6b03738af305c3e503827982e06856de/jflex.tar.zst
#!RemoteAsset:  sha256:1935d5404dcf81dde99f1117e260bf6c4cc043a98b0f0e3db72facf96e562f87
Source51:       %{fedora_lookaside}/jline3.tar.zst/sha512/71be130998ea2ff496c39ef004d8a208f767c150690e0b1f144dd091a06075907b7a370d0f8a36bb7fc4984b3f2c48653a7e7ebedbd187659e2489879cbc42c1/jline3.tar.zst
#!RemoteAsset:  sha256:f03c8f0cf27c990e584e4cc2b5b25c412ac13235a7301a4be34f81f0b0ebc142
Source52:       %{fedora_lookaside}/jsoup.tar.zst/sha512/f90f1a0c7735dfb4b07aca10952cb1fd5af59239a253740046a5b09653c11f1d9e148e87b1a1faaacf70d9ea75244216e511e3b7c422d2dc269bd4ffc0f30447/jsoup.tar.zst
#!RemoteAsset:  sha256:d884a950e62727b9fcb9a5b3962bad59f2cc8172508a5d990661cd03fe632e0b
Source53:       %{fedora_lookaside}/jsr-305.tar.zst/sha512/a554c552f3c9b333bf207155f14957f0344dc905c575853a2aff867517efc067f3bd0d79acb2727c46a788fea63f3d2b2bf344ef583b00232f294fcd8f86b55f/jsr-305.tar.zst
#!RemoteAsset:  sha256:f3299a15384981962891a5f14b7a9be7ef9ed02cc294faddf9bb6696de0349aa
Source54:       %{fedora_lookaside}/junit4.tar.zst/sha512/55a803cf6a7b99d61e6f90b18dbc4897168f2b6e090052960abcdfe1d4275b43947e2678cfba41bd1d9756affd601eb956b57ae57141856b9e909d8f13976126/junit4.tar.zst
#!RemoteAsset:  sha256:f5d3f16f2b74b414dfdee92a8c874a439f7f8fe151b5831f53e9d8fe733d1365
Source55:       %{fedora_lookaside}/junit5.tar.zst/sha512/339f8a0d5934fa628d51616c95a18caf1ca9d48d66c35d04f465ed669c100778b668bbdd6a46c0436307cb165e29485a0f816c704974c457dbfdb918b6287794/junit5.tar.zst
#!RemoteAsset:  sha256:5ca30b0f3a8fe775f56c2f3959ee914350f1bd69900b429b31cb496cef4e2d03
Source56:       %{fedora_lookaside}/kojan-parent.tar.zst/sha512/e48eea142a6cec93064752ca846b8e8a4a7bbd2aa5ec86b0278a0556a9364c713ae3c045d4a3fd01e8e4ea3a8fc1a3b99243900dfac9e59a87ffdebe9fde8bad/kojan-parent.tar.zst
#!RemoteAsset:  sha256:5ff92ca65f57b8758d55ea23a35e6791fd5908534c7c7ec44665de24ce5dedc2
Source57:       %{fedora_lookaside}/kojan-xml.tar.zst/sha512/7dbd718e5555c7eecf31bbf2c19aa166473676742da724457077361d9275738a11f5d6911689c87456464ae54c0733539b6d10e451176ca00dc731b55074fe10/kojan-xml.tar.zst
#!RemoteAsset:  sha256:05b8e7f66c1865cc798b9cbfedd6ced07bfe11351ee617baa07f04379674fd3a
Source58:       %{fedora_lookaside}/log4j.tar.zst/sha512/f8ccc40470dd2b7fcc3e218882274b2c7521250a2b995359158d33730269f459c91b8b828de6e0a28a45ef5e0d8cb050da9c059a724f2752b2ab86e7e7afc6ad/log4j.tar.zst
#!RemoteAsset:  sha256:bb23872ed6b8e3fcad3b69728c4189d3caaef11a95db105d5d9a272af0563ce8
Source59:       %{fedora_lookaside}/mail-api.tar.zst/sha512/ab7ff8fa408b06f0660d7f9329739193a1bccb427d2972d7f6ee90c72d8b7da6c7eaa6a2e9f19dc5a66af4e73a337ff90b1bef1634714bad137fd40efb714151/mail-api.tar.zst
#!RemoteAsset:  sha256:59436e207e51329cb69c0463f558190381085befb82f9c796b6cb54631e131d2
Source60:       %{fedora_lookaside}/maven-antrun-plugin.tar.zst/sha512/986c40b3850fd6108859805f80a10508019cecb8e8876fa354c91140013e4dcd18092011fc15cce7637182e9250c395708ae8bad43e7d678b818b98fae044ac1/maven-antrun-plugin.tar.zst
#!RemoteAsset:  sha256:39d4668daafbdcdc17fc413f84151401613b328c3c94ea9e64a5a318e8b0c665
Source61:       %{fedora_lookaside}/maven-apache-resources.tar.zst/sha512/2aedfbbb46b7140c4472ee53c5faebedf82f8483bd9e87169c9499ea2bd158c46da9a8ec40a7e3bfb7ffa980f434988b55c49ec7b2c614f06d9455fe04a7a702/maven-apache-resources.tar.zst
#!RemoteAsset:  sha256:4baf04b024a200dab8485af02394d42e234c36b5784ad7900e76dcb5b3f5b230
Source62:       %{fedora_lookaside}/maven-archiver.tar.zst/sha512/b566c20a12a358a5a4edfb580f5c919d89aacdf46d2920ce6ba1cba794d8e9a134df53d8af99a79bf8468cb7ee65bb04b0e52f504cf0a68adb70c1d01a50aa8a/maven-archiver.tar.zst
#!RemoteAsset:  sha256:71d4b5e6b197c5a0498a5bab1b17879c11977462e58e958cf1904c584c249000
Source63:       %{fedora_lookaside}/maven-artifact-transfer.tar.zst/sha512/5afbf3f3ce6369d6d1c7361d9f714cc5ccf3699a4d0858afdb616d451ffdc35a95bb26c93b46966f5cfab7ea78c2ba5ae657f6eefa247e1cb35931f765f40388/maven-artifact-transfer.tar.zst
#!RemoteAsset:  sha256:2b72b1032808d9454ffd39d871716ecbe16cdc252ed0c83a4e8211ac983f72a5
Source64:       %{fedora_lookaside}/maven-assembly-plugin.tar.zst/sha512/56945c21e9c4b06eaadbbb09909e986cdcd87186b2d8352cf95295ee9a28727d09bfd30bdfe62bded2452ff789a33bb43977d42ac1a529c995b322c27e9c4ed2/maven-assembly-plugin.tar.zst
#!RemoteAsset:  sha256:a2e637f773859ff638ea8c3280c2b133606d8bcbc104e803248368c8c71ff9e6
Source65:       %{fedora_lookaside}/maven-bundle-plugin.tar.zst/sha512/6f43991b3f3036fce9711a00a095434d62e569d541a880fd8946ddc6592c9ecb2ba9a136c0232b86fc817a142824c0cc914fff9dd95088865cf6b46955f15809/maven-bundle-plugin.tar.zst
#!RemoteAsset:  sha256:6e9ce2dc5374bf1038a258ec55bfc24efdc16330952883af2ac6fb499e3ac12a
Source66:       %{fedora_lookaside}/maven-common-artifact-filters.tar.zst/sha512/dccd329e637712366cac659db6bede34191c8212e2ac5ab9af5af0536d47aa225196b78abca50ae97d4dfbf87b63ce54f10e19ada50b24c7ca60470096f8deef/maven-common-artifact-filters.tar.zst
#!RemoteAsset:  sha256:fc21c8f780feed57ebf088acd2d195be62a8b38a8932c5f6cf57c852910a295e
Source67:       %{fedora_lookaside}/maven-compiler-plugin.tar.zst/sha512/ffde4a5fb65124d3adb8a1271e542c0139428cedd71bb821e82b42023abbe7b48d8c7714d3731222d21afd33f2878fc71b53eb4bc78db64bcb8e9566e1ead633/maven-compiler-plugin.tar.zst
#!RemoteAsset:  sha256:d717b6e8fccf9c6339c9b09acf9c3518fa2b8f80a61f4f04d39cca214b6e0753
Source68:       %{fedora_lookaside}/maven-dependency-analyzer.tar.zst/sha512/f8219d7a9bc79a9d527bdbfa1f9216cc9e9a7d9ec9c11e4001c7c929b9ae48d665c29411504e74aed55ebab4b9a3bb85033aa72b1c802455c025cb7c857620d3/maven-dependency-analyzer.tar.zst
#!RemoteAsset:  sha256:532326e018601c362d938db7507c8c131f560e46ffd8e350d73e09e21555a066
Source69:       %{fedora_lookaside}/maven-dependency-plugin.tar.zst/sha512/fe3c5631497e88ab63c0555038755cfe5777e97e8f9a726bb3d8a146a3552afdad47e43e3ff442bacfbab75b2aa56b208f4d81f0b3861f1bbdbbd39c63eaef72/maven-dependency-plugin.tar.zst
#!RemoteAsset:  sha256:ed22fff128d13adef289306199908c4460371584963421735a00ec8caeb7bbf4
Source70:       %{fedora_lookaside}/maven-dependency-tree.tar.zst/sha512/e5cc9616c7baa826afc1a7b0fad527d918b3b493c64c902220aa2989dbbb7aba1901313e69994a13afaf6963105b991bb24d031fc1c07bba5f2381bd91f38174/maven-dependency-tree.tar.zst
#!RemoteAsset:  sha256:7d9b56884c5084bc758d888473d25d4cfc01aed36d16c3e01f23e320e7a0cc54
Source71:       %{fedora_lookaside}/maven-file-management.tar.zst/sha512/52cd063aa5abd3d9e918311b83cbaa2454842c043df99781ead82bf679cc626f59bde3b3f34b3ed17469e09bf1bb96ca30b604d8fec4c0a892509f4552f543d6/maven-file-management.tar.zst
#!RemoteAsset:  sha256:3c4159ca51edee73e324bbd11ae1f9e3a3c7acf9eb8ebff43e00784311d8e10a
Source72:       https://maven.aliyun.com/repository/central/org/apache/maven/shared/maven-filtering/%{filtering_version}/maven-filtering-%{filtering_version}-source-release.zip
#!RemoteAsset:  sha256:6b1743f814d3e8f973c44b23a09eb2d0d6e37040b002f71ac091e3b4f980bd6b
Source73:       %{fedora_lookaside}/maven-jar-plugin.tar.zst/sha512/286d4223640269f099a820e24a7dd1c7730c81428d2568be4a9b7dcc619cae6b34ea69020d5df72a182de47eccf9e82fe5c5accd83132d3aaef6d9887d64f4d5/maven-jar-plugin.tar.zst
#!RemoteAsset:  sha256:9aae4b1077957ffa6189e2d55c11145ec3a975fbad3fff4e3739df8245b55674
Source74:       %{fedora_lookaside}/maven-parent-pom.tar.zst/sha512/b9a0dc759790b8806b1d795b24a65d6b54eb2841cbd3950598459f2049559acb6d3aa975192b55eb7e3a79d36287bc0de2d1551f866ee6f5d7216d244f2e0062/maven-parent-pom.tar.zst
#!RemoteAsset:  sha256:b1908c2f1b331268b2fb9afd100866ad64674da4d550d9904173a53d1af3e7d4
Source75:       %{fedora_lookaside}/maven-plugin-testing.tar.zst/sha512/73be67e18903cdc58277ede95824263070cfcf18d0de43369196ee8cc8f893a8df4669e89048bdeb810be7c3578e1d080c09c1ef99b47f156529e901a70c6c55/maven-plugin-testing.tar.zst
#!RemoteAsset:  sha256:bd5dc687fb3e3c92e64d68fe560be9d22c71d31c45a1064d11a531383be1a4d6
Source76:       %{fedora_lookaside}/maven-plugin-tools.tar.zst/sha512/7fa6e3bd59dd93836bbbd71630422f7781dac9a448976058f239e777996c4f89f6016e77524651f64bd0eefa55ae159785faad958c5df26e1de53d9a4c7fb9a4/maven-plugin-tools.tar.zst
#!RemoteAsset:  sha256:5dfe25c58f02648df0cf5fbb8a55042c1f8045dcc45030ca5074552f9f43258a
Source77:       %{fedora_lookaside}/maven-remote-resources-plugin.tar.zst/sha512/bef06125bfeee831272d97d1fe29d401ef794b216130947ec5d4e5a3a5412226e52ff2d7b150070665d68580641118de12a89cf31cbbeb3d1c203c50f387ac19/maven-remote-resources-plugin.tar.zst
#!RemoteAsset:  sha256:19f482e7f253b7d8113b7d108fb0761bcdf4e66daccfb065b1b1038375df04a9
Source78:       %{fedora_lookaside}/maven-resolver.tar.zst/sha512/d0d6032226c013cc0d9f45ef2eb1eceb23462c5d38d4fd8741d9d987614399d006fe589798bdd7f8ab666e1fedec3f11f682b27800f18985a342b87fa0774adb/maven-resolver.tar.zst
#!RemoteAsset:  sha256:118a77116fe2c551afc2ef34dc3c48a82bcfc59f90a282b6d79ca01c9dc50227
Source79:       %{fedora_lookaside}/maven-resolver2.tar.zst/sha512/77c3845e7b889d59dc15c36817f06e21d2b02d26b6a4638f4a46ead78463fce20e1efe224dcb34bb18b15f4d54ea0bd79829c967f64185c03e8355cb283f0f5a/maven-resolver2.tar.zst
#!RemoteAsset:  sha256:3a08bc760e3940ab607af7d034c82dfa022c727716237f0d8f4bfcd9c72abf79
Source80:       %{fedora_lookaside}/maven-resources-plugin.tar.zst/sha512/f14edc775e75e543fb0db4a9ddcc64681965c464e2d6f9cd02eb6625a03756c189cecf1db37e35adc110718039635cf7d2d384d3a110b5b285c5892c93864fef/maven-resources-plugin.tar.zst
#!RemoteAsset:  sha256:1ad769db083ceaf9c926014d94d017dec5e76d1706902b4c898d2aeb3bc204f7
Source81:       %{fedora_lookaside}/maven-shared-incremental.tar.zst/sha512/5c2decc2d2b1ec4d63f141867f81631e96dc4eacc11848817cdc7dc3b1d8adab297c0566914141b9b17a67fe45640eea8dc72413d478e83cab57fbcf3d84107a/maven-shared-incremental.tar.zst
#!RemoteAsset:  sha256:72cb98bc1a11b6cd492656e47ae3f4671565b9ae4276c931d1b7eba0f35774e2
Source82:       %{fedora_lookaside}/maven-shared-io.tar.zst/sha512/afef86bbd5a39e8e556550a8a94af1b8ce6770a60fc1f52891e2f183d3781a68be5a9022547230f34e0a4d931415e6c4a4e5eaaa863c9a696b01d26062fa7a6e/maven-shared-io.tar.zst
#!RemoteAsset:  sha256:5c5fb6c42e434cff130bd03abf8651ab736bdbf321983397dbde47e37d607e06
Source83:       %{fedora_lookaside}/maven-shared-utils.tar.zst/sha512/953b52b4a60e959edf8dfc89814f6fa337f56b8f547a0bc914902a8591dbfceafb01af2e1175582e9f232add9001c4607e29c26aceb241b9372b3f41a955b74a/maven-shared-utils.tar.zst
#!RemoteAsset:  sha256:b5a5fc4a9a3262a3b5fa77d720933cc6cb0791f9fe158321f9aa16746e85f985
Source84:       %{fedora_lookaside}/maven-source-plugin.tar.zst/sha512/6ede5ace05e820c4af77a7db3f8c33c868e005f7f87d8996957278e6c87679b436bf9c3ac22b137d29dd93c5ec3eadb5027aa872ec264686726811ce0486c451/maven-source-plugin.tar.zst
#!RemoteAsset:  sha256:68617a84a57825c6c052e2bd473a9a3cf76ab19b287aaed8f5a1dbf786a16a7b
Source85:       %{fedora_lookaside}/maven-surefire.tar.zst/sha512/f146d39a5f42e9cb0c48a507109a8a002d2420e704cc2eb67aa457340c023d57490827755708c7376131250f083aad42b413662a81121724de5bec03eb1aa557/maven-surefire.tar.zst
#!RemoteAsset:  sha256:415a3a37d6553988bd22ee97a409c2bc34acf647d8f4c6b3c38a453d60210f4a
Source86:       %{fedora_lookaside}/maven-verifier.tar.zst/sha512/484e790a170d6f4a6461c00c21289876797baac9b0b6058492ee876dee522793a78bda47d2729903f55a7a363e278e9206a89321a4a9c8010d62964205bbfc4e/maven-verifier.tar.zst
#!RemoteAsset:  sha256:6ec5df38944e4de82991bef9f0b8f8a4b111d1199ace916b2fa0bc85d142e5c2
Source87:       %{fedora_lookaside}/maven-wagon.tar.zst/sha512/3f201242de1444426a647ae5955400e064744bc0de8b17505827eee0701c453cbe00fe402cb1c58bb292a236f8695b41e44803f961dc6aa85b2e25466c7177e6/maven-wagon.tar.zst
#!RemoteAsset:  sha256:a0282cd0155f8f213a2cb02a55e44284e888667c8fb101355a788b4e1ea1c9e2
Source88:       %{fedora_lookaside}/maven.tar.zst/sha512/84bd033f727ca0b12d952df228d3e1e7818c63fdede2beb7b0fd74023f61f475602e4b1d21165502cadd2e6bd54b8d338087ae4f8190606def0e4ba4b8dc1bbe/maven.tar.zst
#!RemoteAsset:  sha256:ae4a25acbb0828441fd377e468eb14a2c04557d59603ec3a53b09f0b1df5399e
Source89:       %{fedora_lookaside}/maven4.tar.zst/sha512/75d96c2ee1b2d621ac9415633524d055b4c996bb461eca3b09f53fa9c6ac329003d633a15d5a5846771b46f66f22d183b3a7c7fb96953715d1ba7a7099fe969a/maven4.tar.zst
#!RemoteAsset:  sha256:286aa0215d15c392b03cd53b8d8366c01602d162a49b938580a2264711067a0b
Source90:       %{fedora_lookaside}/mockito.tar.zst/sha512/2258785213c36dd99d70684d45266ce80dcf00193ec381d854b41669ce5f3afe3037d4477e777b8dc660b5bfa5c3ef3d04d60cfc505ce68355aa71ab4c6d17a6/mockito.tar.zst
#!RemoteAsset:  sha256:27d457428c266fc31c9c826b1ee66209ada28fa88e12ea609b086df12b0cedaf
Source91:       %{fedora_lookaside}/modello.tar.zst/sha512/83c1c9689eb1f85a2c10e75ca555580f1d7d8163d0b5c18aab81276b7f5fdb8f9aa59b66f4d27dde4a7069a840b4a4257fa7ebb0328a4038636de86d868823e3/modello.tar.zst
#!RemoteAsset:  sha256:8e6e6e978f46589c8895f623ab0515bdcc1bd93cadc9965b7cd3759be581a117
Source92:       %{fedora_lookaside}/moditect.tar.zst/sha512/6ff6ebe8d764ff10fe3598749ba2a3491a539be2c0e843f5da25dd241c3130b187df6530a00e152767da88c5b32f423210f7c28fa7dbe4c639c06db13cb2b49e/moditect.tar.zst
#!RemoteAsset:  sha256:862e0ecf404add92c5c2e700c221ac7b0fde7108a949b4157e8aa2cf0f2c5dfc
Source93:       %{fedora_lookaside}/modulemaker-maven-plugin.tar.zst/sha512/9d1be6e52062dae9b1eb39eb5f235fbe5e0e055e3067f433d416e0e6c20e44a680088fed04c694eb4480968eec61e79d5e9815ae896a4a4c313d59b8160a3bce/modulemaker-maven-plugin.tar.zst
#!RemoteAsset:  sha256:5cc8a3f3deb0eee227c7b6782792c2328e5c63917da7f86813f585f91f757cd7
Source94:       %{fedora_lookaside}/mojo-parent-pom.tar.zst/sha512/95efd2a9bb4dd57f1b361bfe097518982bfbf4aa26d496d2582eb62b69c0e2ddb22ae904040a7f22e540c8548f036aea90728ee8f043034af1e20eb67e79727e/mojo-parent-pom.tar.zst
#!RemoteAsset:  sha256:9160c66297b67f130354e460b97be89c608b23c805c5d75a46194454b9871cc5
Source95:       %{fedora_lookaside}/objenesis.tar.zst/sha512/3d76003c585ad9fda3176db7044854cab7f88af04068262bbadd5d3222c32049d3f9f7f2a99cbf928bb4f9c625b7f9309c42fbdd29af4915a0f97acb8ecb698f/objenesis.tar.zst
#!RemoteAsset:  sha256:8e8b91533f879439b43a3be362f5bc05a3a4aa27720f33940b2e15de645b732f
Source96:       %{fedora_lookaside}/opentest4j.tar.zst/sha512/8118ed2ce4fd46c2670aa7ba816e89998f1fd4b799925e492aedd28f3d6875ba0ed71fc9efbcb29e7f8cc8d4ce2cc8187f7174d193adebcc9c0db57d207470f0/opentest4j.tar.zst
#!RemoteAsset:  sha256:013e5ca151c12fbdb181f6168e342655370a6104f9a07ca04b87193cc80af1ad
Source97:       %{fedora_lookaside}/osgi-annotation.tar.zst/sha512/cb5e2490ea8abdcca21552c7ad0646db8e9f573391a0938e188ce8351c7fddabd880c22061910c790fb07b968be745dcc14e964c8f09a362a005a73fd2616c38/osgi-annotation.tar.zst
#!RemoteAsset:  sha256:2803d780cd1d5bab5a4743ba46854a362e3d9c667602191ec92ebf1955f1a006
Source98:       %{fedora_lookaside}/osgi-cmpn.tar.zst/sha512/b4f641f0b624fbd9de763ccb7dc603dcfc9d1bffa52334008d5758d7f27aaa170bbb1df32ce23a37cd991c116dc047c2d38594dedea782d8939e8f4938383e82/osgi-cmpn.tar.zst
#!RemoteAsset:  sha256:dca0a78c8616b3148a47f1fade31270440b22a5a733f80877afc1f902511e98d
Source99:       %{fedora_lookaside}/osgi-core.tar.zst/sha512/5be2dd993087cea135425e0f344be7ee50b798ec1bc29da466d789617e85861f9cd9726434e53764e4c40a2ca39d8aa2d72e4199f58fcc45dae8afa52a25fe61/osgi-core.tar.zst
#!RemoteAsset:  sha256:fb32e5363abd3aa9a106aff6f679d6a195bab0732e6191bd6b99f282fa47f1a6
Source100:      %{fedora_lookaside}/picocli.tar.zst/sha512/8241b0d3f43f2b7da3624db241712967c955fa73a3c439e2c93acedc8d0c5616564230ec87383db013d936c119deb63dddb8d2a89ed8793f291a537cc6b15f8a/picocli.tar.zst
#!RemoteAsset:  sha256:8b0edb717bce2d9e337003df148ff43e7d46723a77d2c7a62766c87c3aaae3cb
Source101:      %{fedora_lookaside}/plexus-archiver.tar.zst/sha512/6245964057199abd1fbd512d6f778ab8938f295bfcdea87a078ccc5c090ddcbeff1adbbc47716e045af60e498deec9a250f7f77e6d0e0bf1451ac5a90c522c31/plexus-archiver.tar.zst
#!RemoteAsset:  sha256:9bfe2eeabe28375bd86e2ee72d895b2b68d17b7f3dc3e2c74fb34e1043d84ba9
Source102:      %{fedora_lookaside}/plexus-build-api.tar.zst/sha512/0f78d6f9b00e21f7c9f87fae751f933a6a5ba791b75b0635cc69ed259729f0624bc589733483472a2987ca66de64eb7f9c2562c0b9014034ca6fffc0b60fe2d3/plexus-build-api.tar.zst
#!RemoteAsset:  sha256:95d3266b4c7c5af9443bdd3e9dcfd38041b052b0f1e737eb31ee6da63b542346
Source103:      %{fedora_lookaside}/plexus-build-api0.tar.zst/sha512/7932ad88969aa5a8e02ebf5c7f9bdc582dec3c0ed4a37d8221b401bc9c7f090c3a7360a5a4ae2e9012cdf863f10c3a4f3c5d596b210a2b070c1e19c6aebae249/plexus-build-api0.tar.zst
#!RemoteAsset:  sha256:94fc977cde61f9d7eb5c238162e061e96ed6f346d3b1fb44508c961837176f07
Source104:      %{fedora_lookaside}/plexus-cipher.tar.zst/sha512/90de001cdcac49a985d7ea8a71e67d5d59a47408b410b969bf98a618899b32b03f4cbbeda97f03a58af1b6699f9ca9c50097ce88987492fc92e89ab3e8d0c824/plexus-cipher.tar.zst
#!RemoteAsset:  sha256:398b13571528cb380b833513352d276ed69f642cf9c302dc9fe3239436209819
Source105:      %{fedora_lookaside}/plexus-classworlds.tar.zst/sha512/04060cb286681ae2d7b2e3f0d0e54278ca4f294d0c14903ce97ebd0932217629baa820ad7f6bd0f68ca17aade633c27b00f85dd1f964a6d39e533663e971810c/plexus-classworlds.tar.zst
#!RemoteAsset:  sha256:e5be1b31d05c5aa0b1af73e0d8d7b2b0c1f4d92ae73c6eb6218275e4055e75cb
Source106:      %{fedora_lookaside}/plexus-compiler.tar.zst/sha512/2b2df3737fdd5198d13b2d52b24e7b27bd032e1fafa7d1c6a0d20e618267c573be91de51777a955cb4f2019f58d7a6b7246fae40bfc098fa34956188279c106b/plexus-compiler.tar.zst
#!RemoteAsset:  sha256:e8e65278789afeb7022c5e68771136b8050cdb152aaa179c0d8cfa2b57ef9ccc
Source107:      %{fedora_lookaside}/plexus-containers.tar.zst/sha512/66668b76cdfc8401d28d790ab3ae3c98f08cf8e0b5c334a5220ab691eb4c51b8d853cfe231e90a0d84b40fa66f017945edef7aa03e1926df1e77600009aef55d/plexus-containers.tar.zst
#!RemoteAsset:  sha256:1e79ba8f40582eea475029a4132c04ec157596b9ff5aa5f6f176d2c9638df8fb
Source108:      %{fedora_lookaside}/plexus-interactivity.tar.zst/sha512/e9d6b32143e052edd4be8478f6d2820173be84283091981ae2cc2a0eac786ece2e8843de4456c656780844b7fca6ee68241eef0cd9032a1d61b5f1737a144efd/plexus-interactivity.tar.zst
#!RemoteAsset:  sha256:85a3817178440480e9d07c32aa11f2ac9882767b67c1ffcfa78bb431f1ef6c22
Source109:      %{fedora_lookaside}/plexus-interpolation.tar.zst/sha512/d711885517e275104ba9b0063a8a60d98dde684dadc48bf75725ca8a7202d7eb9e1b7bbee733aaf55db7c1a716bf9db0b28cafac350d9ec05feb8be32b3a228d/plexus-interpolation.tar.zst
#!RemoteAsset:  sha256:b276e84c8116d2cfe780c9d86e2c98bbfaec71038e2149753454af81fed714cf
Source110:      %{fedora_lookaside}/plexus-io.tar.zst/sha512/1371230edeb8f60bd6660da0cf46475b6d86459878b7448492338fdd2e4b625d58f96461a670d99cd814967115a62fbdec8deb93c6a22efcb590d198a73b8921/plexus-io.tar.zst
#!RemoteAsset:  sha256:98e9e259eb7a489437463a86aa17c6b96d6041d90acbf2e0bfa0b9ba887b7767
Source111:      %{fedora_lookaside}/plexus-languages.tar.zst/sha512/86e2979e552b00339595343a72d3c0edf40534de72646c6d1dd9e2244788c437bfaa2562d69d69efcabd056d72aef723ced30c6d8712c208260e232ad70ce3d8/plexus-languages.tar.zst
#!RemoteAsset:  sha256:d7248b6f1ceec461a4882f899277331212f0a3fb74e6144623ccb2ac59213699
Source112:      %{fedora_lookaside}/plexus-pom.tar.zst/sha512/3f1e0c89d9129181d92586e1f55c7f7f29a6bd3bc150cdbe3d424bb3bfecca3dce5faeaf7f52805f107066b70ece1a7658161e29480ed3892ad25db5825df907/plexus-pom.tar.zst
#!RemoteAsset:  sha256:8204a8f1b2a8e1fb0316c972b115e9e8ac963281031db613788023031acf59dd
Source113:      %{fedora_lookaside}/plexus-resources.tar.zst/sha512/ea1d9d16733c549f30fdced3a06ff514ee0d39b890b68339b7f28f104b52dedadf8cd9c441f5e12c5f4aaa61b58af3fed1393434133d6e7cb0f4bb59025769c6/plexus-resources.tar.zst
#!RemoteAsset:  sha256:5c94eafac7562b3f27f89c9e6fa5bdf291cad3172cd31fd5b8faf65b4d517a92
Source114:      %{fedora_lookaside}/plexus-sec-dispatcher.tar.zst/sha512/8f558e281e3df28187b2d305648f56b42efad127dc0a481b2ac0fe2c0146491bc1053ead3f920f4aa153d67e394c34bcc6afe46aee5ab74799dcf6baf4dd20f6/plexus-sec-dispatcher.tar.zst
#!RemoteAsset:  sha256:3027bf1cce74e504113dbdabe22353c060db4ca6678816c58c822d914561d525
Source115:      %{fedora_lookaside}/plexus-sec-dispatcher4.tar.zst/sha512/5067de4c02e328207cdbcdf1c122e57cadee8b2cb01a34696ca420b4410e487cab6d81d50bc6fe1c54fd287678a361e0118ad2b0a5faa5ea9d1fa743cdbd8728/plexus-sec-dispatcher4.tar.zst
#!RemoteAsset:  sha256:bc66cd5d6ce9ef3eb0a0755a706cfb3d79f95bb9b980aafdc04280ca6622946b
Source116:      %{fedora_lookaside}/plexus-testing.tar.zst/sha512/3eeb9ba6b97dfdeebca0c61092e94992ad7bf706614474d8f6ac715a8d84500e19267968e5d97fc5b93fd817bd9f326b9546c287436a968b3770d1daaa17099e/plexus-testing.tar.zst
#!RemoteAsset:  sha256:8d621eb79003d4ddefe941ab6faa19c233b03f915a0683f5c8052347cc99a2ec
Source117:      %{fedora_lookaside}/plexus-utils.tar.zst/sha512/b472d4d77264a3bd4f29ded69d3cb6c079f2fafc8323bfe08fb25547c39610f5b9326e21498cc815054ddd9b0e1df7d6d849d4e713937e2d0b736a6d1af9d1b9/plexus-utils.tar.zst
#!RemoteAsset:  sha256:533ca373b29a74f1beccd95952d047fe14ae3963dab7f7f93456d8a5f72d9dba
Source118:      %{fedora_lookaside}/plexus-utils4.tar.zst/sha512/71e88385c2f6a6d87a8d217b60dcdea32ddc5cbe82592051b5926d4fced1f4d6b0f44ae62bb333c1e8ecf6305730903b54e112dae269b9b66326004db4439f0e/plexus-utils4.tar.zst
#!RemoteAsset:  sha256:f14a3027fd0692a55e9552a9844b3df9defc8f792f0996a8f057b987e5a1a87c
Source119:      %{fedora_lookaside}/plexus-xml.tar.zst/sha512/adceaba31c0fe0def2524994bf360557f2a8f1d345c4e1c653404a67be443c3be6556b9c00d17e676402fe82c49205a66e46c86adbddf76d66d54f708e57573f/plexus-xml.tar.zst
#!RemoteAsset:  sha256:e71b10a7ea98046dbc59e4e15ff2c65120c27610dfcdc91661054736adaebc2c
Source120:      %{fedora_lookaside}/qdox.tar.zst/sha512/df4dabd19cae02c8c222575e5521d131da01163067b42e6989503f6330f65ef9a8a3aaaa7e798d8fb215b09243ee2b9fae66eb1a40f78a3665dfa3014527da12/qdox.tar.zst
#!RemoteAsset:  sha256:c758fe22c8db86c1ee5c8990b4f4efcfd826260bd58cfe73cbe7d680eb2eea98
Source121:      %{fedora_lookaside}/servlet-api.tar.zst/sha512/ddbd56d186a211e41ab5ec4594cecdb84d035555f918329e8c50862837f82266cd6bec13bcc06accc66b12782bdc995a1d500e71911bfe0260d49244ce3d5167/servlet-api.tar.zst
#!RemoteAsset:  sha256:c12185c06a2aa1a2097e953c5b4273523eba9aae7e4d6060c86cc1be9af096b3
Source122:      %{fedora_lookaside}/sisu.tar.zst/sha512/0a75d5be790294f4b08262ddafbf3228885d9999f5f2d5d533b5d8015a6105e950afc3a78a01059efab0da21179e3a881a388273630eeab178217b81e2682b75/sisu.tar.zst
#!RemoteAsset:  sha256:a4781add6eb50aa084e0345fc89c56a169b600347dab9d761c19faa4ccf20910
Source123:      %{fedora_lookaside}/slf4j.tar.zst/sha512/1af50e5ccab91200f3d48b1e69a6408bfcdf9d8c26baa4490533b8031c70977c11e0025eb3e4158102af699610a5e4c3ecdc87894c04a3a4c8a6b787e16ea213/slf4j.tar.zst
#!RemoteAsset:  sha256:d42561c9bc5e8628a83b01e748350081966750a9f18fd991797aecb3f97c96b3
Source124:      %{fedora_lookaside}/slf4j2.tar.zst/sha512/0ffd55e23cbe886ab829fef63330c1310465d013f7bfc816108c81b0f4ed2bdbac4696436c7248fd377e296ad1bc7e11f9027312b8366fd40761c2fffe419583/slf4j2.tar.zst
#!RemoteAsset:  sha256:348d50b86eb69fe4e4086872457f14b7e0adcd67ad4c028f57ec0f8429fe6e49
Source125:      %{fedora_lookaside}/stax2-api.tar.zst/sha512/43c9b38bcfecc2b39bc494695c0dd008da8d4af67de2f3602da64e5d36d168739085a2690d99c3a824db253cc233b9bf0fd652e7e368184e009e1ffc5f13a2a6/stax2-api.tar.zst
#!RemoteAsset:  sha256:f4656378eec016bcef87a3f40cecbb27af07763189321238c6e92a113a44c34d
Source126:      %{fedora_lookaside}/testng.tar.zst/sha512/cb8f066992718f5d6b69166f3537edd48b3cfac4c012b5f2c517206872fe2237558aad33d31bdd6217ac60f47109bde1be0d45bf573de38b678c95cf44a828e6/testng.tar.zst
#!RemoteAsset:  sha256:1dc74ea616ee853643693d412041db1b5292b92557183b8a1085e329cd488199
Source127:      %{fedora_lookaside}/univocity-parsers.tar.zst/sha512/81ec7ddfffd19d2ef636127558cd3f4cd1ed924118efc0850ef4cf7d37c77186b3ceef9e95c12a1ed8fe07f6635d1d06e3470668fe3f85115c2b0c988e49b7cf/univocity-parsers.tar.zst
#!RemoteAsset:  sha256:25d7206b5caa7da0470802571363962597b3e6be2d3b31cba4233baa5034ad1c
Source128:      %{fedora_lookaside}/velocity-engine.tar.zst/sha512/60cbd4d02524f8329907f9e30d6cb93953842fefb1f154a6114c9962de453e69fc4689c166cd0f7e30769153385e3f17acf433adab9ca6712a683fa3bed86bb5/velocity-engine.tar.zst
#!RemoteAsset:  sha256:ced9ff4167b86af5ff2fb7fa495dcbba22f8e2f3295423e4fc7f19add65ed842
Source129:      %{fedora_lookaside}/woodstox.tar.zst/sha512/5ee45cd64c586398625044714d29c042d6245b6c2339f50ccdb38aee5fc5edfbd77f131a571c2d21851da765c37ac46fddfc5244f2c44cb4b65e03e6ff14c4c3/woodstox.tar.zst
#!RemoteAsset:  sha256:7d015ae554a83e6d24a20cc43ce073272ce6bf3014e782136ae749cc28352802
Source130:      %{fedora_lookaside}/xmlunit.tar.zst/sha512/4129fd851f201ca199ced8df9831d36a2ae9a2c7c6e06f4c5740b3cdc9cc6087e3f7b46b3c3d1c469475f8aace058d15708135274710024cafc5693d69ce7ed8/xmlunit.tar.zst
#!RemoteAsset:  sha256:1d3b2fb9bc780d5ece502043a781316535d72abfcee2c26fbf8367cb769a4728
Source131:      %{fedora_lookaside}/xmvn.tar.zst/sha512/b798871021d32932e741ccad03e997babccb5eb805045d5840b25b9bd49343348ac722c960024f70928032fc13c8fdde94a97956c7e0b8bf2305a0984fb0958c/xmvn.tar.zst
#!RemoteAsset:  sha256:16d5865a0245843d6580c60241a53732891a1e319f4f19a1bd7048f1a5145155
Source132:      %{fedora_lookaside}/xz-java.tar.zst/sha512/afff50ad20bd44b990fbe017e4e86ecfa7d5e68e61cc271aa561ac146b89e07dcf9f5a5182abb20f0894c4916f79a0dc4fbe43c4f28724f3ab63ca345a555a1e/xz-java.tar.zst

BuildArch:      noarch

BuildRequires:  byaccj
BuildRequires:  java-devel
BuildRequires:  jurand
BuildRequires:  patch
BuildRequires:  tar
BuildRequires:  unzip
BuildRequires:  zstd

Requires:       bash
Requires:       coreutils
Requires:       java-devel
Requires:       javapackages-common
Requires:       lujavrite
Requires:       procps-ng

%description
Java Packages Bootstrap builds a Maven and XMvn toolchain from upstream Java
sources. It supplies the tools needed to build the first Java RPMs and
generate Maven artifact metadata from their contents.

%prep
%autosetup
mkdir archive
cp -p %{sources} archive/
# Use Dola's Lua 5.4 support for the openRuyi runtime.
rm patches/dola/0005-Switch-to-Lua-5.5.patch
# The Resources Plugin needs ChangeDetection from Maven Filtering 3.5.
# Give the bootstrap builder the same sources as the standalone RPM.
unzip -q %{SOURCE72} 'maven-filtering-%{filtering_version}/src/main/*'
tar --zstd -cf archive/maven-filtering.tar.zst \
    --transform='s,^maven-filtering-%{filtering_version},downstream/maven-filtering,' \
    maven-filtering-%{filtering_version}/src/main
sed -i 's/^version=.*/version=%{filtering_version}/' project/maven-filtering.properties
./downstream.sh prep-from-archive

# Dola loads libjvm directly from the openRuyi JDK installation.
sed -i 's|%%{_jvmdir}/jre-[0-9][0-9]*-openjdk|%{jpb_java_home}|' \
    downstream/dola/dola-bsx/src/main/rpm/macros.dola-bsx

%build
export JAVA_HOME=%{jpb_java_home}
./mbi.sh build -parallel

%install
export JAVA_HOME=%{jpb_java_home}
./mbi.sh dist \
    -javaCmdPath=%{jpb_java_home}/bin/java \
    -basePackageName=%{name} \
    -installRoot=%{buildroot} \
    -mavenHomePath=%{jpb_home} \
    -metadataPath=%{jpb_metadata} \
    -artifactsPath=%{_datadir} \
    -launchersPath=%{jpb_bin} \
    -licensesPath=%{_licensedir}/%{name}

# MBI generates a minimal manifest. Plexus Java compiles its Java 9
# descriptor against the automatic module name of javaparser-core.
echo 'Automatic-Module-Name: com.github.javaparser.core' > javaparser.mf
jar --update --file %{buildroot}%{jpb_home}/javaparser-core.jar --manifest javaparser.mf

dola=downstream/dola
rpm_macros=%{buildroot}%{_rpmmacrodir}
classworlds=%{buildroot}%{jpb_config}/dola/classworlds

install -Dpm 0644 \
    "$dola/dola-bsx/src/main/lua/dola-bsx.lua" \
    "%{buildroot}%{_rpmluadir}/%{name}-dola-bsx.lua"
install -Dpm 0644 \
    "$dola/dola-dbs/src/main/lua/dola-dbs.lua" \
    "%{buildroot}%{_rpmluadir}/%{name}-dola-dbs.lua"
install -Dpm 0644 \
    "$dola/dola-generator/src/main/lua/dola-generator.lua" \
    "%{buildroot}%{_rpmluadir}/%{name}-dola-generator.lua"

install -Dpm 0644 \
    "$dola/dola-bsx/src/main/rpm/macros.dola-bsx" \
    "$rpm_macros/macros.jpb-dola-bsx"
install -Dpm 0644 \
    "$dola/dola-dbs/src/main/rpm/macros.dola-dbs" \
    "$rpm_macros/macros.zzz-jpb-dola-dbs"
install -Dpm 0644 \
    "$dola/dola-generator/src/main/rpm/macros.dola-generator" \
    "$rpm_macros/macros.jpb-dola-generator"
install -Dpm 0644 \
    "$dola/dola-generator/src/main/rpm/macros.dola-generator-etc" \
    "%{buildroot}%{_sysconfdir}/rpm/macros.jpb-dola-generator-etc"
install -Dpm 0644 \
    "$dola/dola-generator/src/main/rpm/dolagen.attr" \
    "%{buildroot}%{_fileattrsdir}/jpbdolagen.attr"

install -Dpm 0644 \
    "$dola/dola-bsx/src/main/conf/dola-bsx.conf" \
    "$classworlds/00-dola-bsx.conf"
install -Dpm 0644 \
    "$dola/dola-bsx-api/src/main/conf/dola-bsx-api.conf" \
    "$classworlds/02-dola-bsx-api.conf"
install -Dpm 0644 \
    "$dola/dola-generator/src/main/conf/dola-generator.conf" \
    "$classworlds/03-dola-generator.conf"
install -Dpm 0644 \
    "$dola/dola-dbs/src/main/conf/dola-dbs.conf" \
    "$classworlds/04-dola-dbs.conf"

cat > "$rpm_macros/macros.javapackages-bootstrap" <<'JPB_MACROS'
%%jpb_env PATH=%{jpb_bin}:%{jpb_java_home}/bin:$PATH
%%java_home %{jpb_java_home}
JPB_MACROS

install -Dpm 0644 %{SOURCE1} %{buildroot}%{_licensedir}/%{name}/PACKAGE-LICENSING
./downstream.sh bundled-provides > bundled-provides.txt

%check
%{buildroot}%{jpb_bin}/xmvn --version

%files
%doc README.md AUTHORS
%license %{_licensedir}/%{name}/
%{jpb_home}/
%{jpb_bin}/
%dir %{jpb_config}
%dir %{jpb_config}/dola
%dir %{jpb_config}/dola/classworlds
%config(noreplace) %{jpb_config}/dola/classworlds/*.conf
%{_rpmluadir}/%{name}-dola-*.lua
%{_rpmmacrodir}/macros.javapackages-bootstrap
%{_rpmmacrodir}/macros.jpb-dola-*
%{_rpmmacrodir}/macros.zzz-jpb-dola-dbs
%config(noreplace) %{_sysconfdir}/rpm/macros.jpb-dola-generator-etc
%{_fileattrsdir}/jpbdolagen.attr

%changelog
%autochangelog
