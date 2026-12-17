#!/bin/sh
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

export CATALINA_HOME=/usr/libexec/tomcat
export CATALINA_BASE="${CATALINA_BASE:-/var/lib/tomcat}"
export JRE_HOME="${JRE_HOME:-${JAVA_HOME:-/usr/lib64/jvm/default-java}}"
exec "$CATALINA_HOME/bin/catalina.sh" "$@"
