#!/bin/sh
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

set -e

testng_classpath=$(build-classpath testng beust-jcommander/jcommander \
    slf4j/slf4j-api slf4j/slf4j-simple snakeyaml/snakeyaml google-guice/guice \
    guava/guava guava/failureaccess jakarta-inject1.0/javax.inject aopalliance/aopalliance)
exec java -cp "$testng_classpath:${CLASSPATH:-.}" org.testng.TestNG "$@"
