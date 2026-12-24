// SPDX-License-Identifier: UPL-1.0
// From sdk/mx.sdk/suite.py in Oracle GraalVM 23.1.2.
module org.graalvm.nativeimage {
    requires transitive org.graalvm.word;
    exports com.oracle.svm.core.annotate;
    exports org.graalvm.nativeimage.hosted;
    exports org.graalvm.nativeimage.c.function;
    exports org.graalvm.nativeimage.c.struct;
    exports org.graalvm.nativeimage.c.type;
    exports org.graalvm.nativeimage.c.constant;
    exports org.graalvm.nativeimage.c;
    exports org.graalvm.nativeimage;
    exports org.graalvm.nativeimage.impl to org.graalvm.nativeimage.pointsto,
        org.graalvm.nativeimage.base,
        org.graalvm.nativeimage.builder,
        org.graalvm.nativeimage.configure,
        com.oracle.svm.svm_enterprise,
        org.graalvm.extraimage.builder,
        org.graalvm.truffle.runtime.svm,
        com.oracle.svm.enterprise.truffle,
        org.graalvm.nativeimage.foreign;
    exports org.graalvm.nativeimage.impl.clinit to org.graalvm.nativeimage.builder;
    provides org.graalvm.nativeimage.Platform with
        org.graalvm.nativeimage.Platform.LINUX_AMD64,
        org.graalvm.nativeimage.Platform.LINUX_AARCH64,
        org.graalvm.nativeimage.Platform.LINUX_RISCV64,
        org.graalvm.nativeimage.Platform.ANDROID_AARCH64,
        org.graalvm.nativeimage.Platform.IOS_AMD64,
        org.graalvm.nativeimage.Platform.IOS_AARCH64,
        org.graalvm.nativeimage.Platform.MACOS_AMD64,
        org.graalvm.nativeimage.Platform.MACOS_AARCH64,
        org.graalvm.nativeimage.Platform.WINDOWS_AMD64,
        org.graalvm.nativeimage.Platform.WINDOWS_AARCH64;
}
