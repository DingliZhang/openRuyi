#!/bin/sh
# SPDX-License-Identifier: MulanPSL-2.0
set -eu

export JAVA_HOME="${JAVA_HOME:-@JAVA_HOME@}"
export SPARK_HOME="${SPARK_HOME:-@SPARK_HOME@}"
command=${0##*/}
command=${command#apache-}
if [ "$command" = spark-example ]; then
    command=run-example
fi
exec "$SPARK_HOME/bin/$command" "$@"
