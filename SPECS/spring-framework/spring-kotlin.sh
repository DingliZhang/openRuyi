#!/bin/bash
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

set -euo pipefail

module=$1
classpath=$2
find src/main/kotlin -name '*.kt' | sort > target/kotlin.sources
kotlinc -J-Xmx2g -J-XX:ActiveProcessorCount=4 -no-stdlib -no-reflect -jvm-target 17 -java-parameters \
    -module-name "org.springframework_$module" -classpath "$classpath" -d target/classes @target/kotlin.sources
