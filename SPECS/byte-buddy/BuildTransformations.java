// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

package org.openruyi.bytebuddy;

import java.io.File;
import java.util.Arrays;
import java.util.List;

import net.bytebuddy.ClassFileVersion;
import net.bytebuddy.build.AccessControllerPlugin;
import net.bytebuddy.build.CachedReturnPlugin;
import net.bytebuddy.build.DispatcherAnnotationPlugin;
import net.bytebuddy.build.EntryPoint;
import net.bytebuddy.build.HashCodeAndEqualsPlugin;
import net.bytebuddy.build.Plugin;
import net.bytebuddy.build.RepeatedAnnotationPlugin;
import net.bytebuddy.build.SafeVarargsPlugin;
import net.bytebuddy.dynamic.ClassFileLocator;
import net.bytebuddy.dynamic.scaffold.inline.MethodNameTransformer;

public final class BuildTransformations {
    public static void main(String[] arguments) throws Exception {
        File classes = new File(arguments[0]);
        List<Plugin.Factory> transformations = Arrays.asList(
            new Plugin.Factory.Simple(new HashCodeAndEqualsPlugin.WithNonNullableFields(
                "net.bytebuddy.utility.nullability.MaybeNull")),
            new Plugin.Factory.Simple(new CachedReturnPlugin()),
            new Plugin.Factory.Simple(new AccessControllerPlugin("net.bytebuddy.securitymanager")),
            new Plugin.Factory.Simple(new DispatcherAnnotationPlugin()),
            new Plugin.Factory.Simple(new RepeatedAnnotationPlugin()),
            new Plugin.Factory.Simple(new SafeVarargsPlugin())
        );
        Plugin.Engine.Summary result = Plugin.Engine.Default.of(
            new EntryPoint.Unvalidated(EntryPoint.Default.REDEFINE),
            ClassFileVersion.JAVA_V8,
            new MethodNameTransformer.Suffixing("byteBuddyBuild")
        ).with(ClassFileLocator.ForClassLoader.ofSystemLoader()).apply(classes, classes, transformations);
        if (!result.getFailed().isEmpty() || result.getTransformed().isEmpty()) {
            throw new IllegalStateException("Byte Buddy transformations were incomplete " + result.getFailed());
        }
        System.out.println("Applied Byte Buddy release transformations to "
            + result.getTransformed().size() + " classes");
    }
}
