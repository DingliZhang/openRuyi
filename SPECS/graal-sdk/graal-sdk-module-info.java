// SPDX-License-Identifier: UPL-1.0
// From sdk/mx.sdk/suite.py in Oracle GraalVM 23.1.2.
module org.graalvm.sdk {
    requires transitive java.logging;
    requires transitive org.graalvm.word;
    requires transitive org.graalvm.polyglot;
    requires transitive org.graalvm.nativeimage;
    requires transitive org.graalvm.collections;
    exports org.graalvm.sdk;
}
