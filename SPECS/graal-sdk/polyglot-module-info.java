// SPDX-License-Identifier: UPL-1.0
// From sdk/mx.sdk/suite.py in Oracle GraalVM 23.1.2.
module org.graalvm.polyglot {
    requires transitive java.logging;
    requires org.graalvm.word;
    requires org.graalvm.nativeimage;
    requires org.graalvm.collections;
    requires java.sql;
    requires java.management;
    requires jdk.unsupported;
    requires jdk.management;
    requires jdk.jfr;
    exports org.graalvm.home;
    exports org.graalvm.home.impl;
    exports org.graalvm.polyglot.proxy;
    exports org.graalvm.polyglot.io;
    exports org.graalvm.polyglot.management;
    exports org.graalvm.polyglot;
    exports org.graalvm.options;
    exports org.graalvm.polyglot.impl to org.graalvm.truffle,
        com.oracle.truffle.enterprise;
    opens org.graalvm.polyglot to org.graalvm.truffle;
    uses org.graalvm.polyglot.impl.AbstractPolyglotImpl;
    uses org.graalvm.home.HomeFinder;
    provides org.graalvm.home.HomeFinder with org.graalvm.home.impl.DefaultHomeFinder;
}
