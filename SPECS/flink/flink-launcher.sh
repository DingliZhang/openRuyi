#!/bin/sh
# SPDX-License-Identifier: MulanPSL-2.0
set -eu

export JAVA_HOME="${JAVA_HOME:-@JAVA_HOME@}"
export FLINK_HOME="${FLINK_HOME:-@FLINK_HOME@}"
export FLINK_CONF_DIR="${FLINK_CONF_DIR:-@FLINK_CONF_DIR@}"
# The YARN command line loads Hadoop configuration even in local mode.
export HADOOP_CLASSPATH="${HADOOP_CLASSPATH:-@HADOOP_CLIENT_CP@}"
command=${0##*/}
case "$command" in
    flink-start-cluster) command=start-cluster.sh ;;
    flink-stop-cluster) command=stop-cluster.sh ;;
esac
exec "$FLINK_HOME/bin/$command" "$@"
