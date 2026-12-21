#!/bin/sh
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

set -e

testng_classpath=$(build-classpath testng beust-jcommander/jcommander \
    slf4j-1/slf4j-api slf4j-1/slf4j-simple snakeyaml/snakeyaml google-guice/guice \
    guava-32/guava guava-32/failureaccess jakarta-inject-1/javax.inject jakarta-inject/jakarta.inject-api aopalliance/aopalliance)
exec java -cp "$testng_classpath:${CLASSPATH:-.}" org.testng.TestNG "$@"
