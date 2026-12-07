// SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
//
// SPDX-License-Identifier: MulanPSL-2.0

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

import net.rubygrapefruit.platform.Native;
import net.rubygrapefruit.platform.Process;
import org.gradle.fileevents.FileEvents;
import org.gradle.fileevents.FileWatchEvent;
import org.gradle.fileevents.internal.LinuxFileEventFunctions;

final class GradleNativeSmoke {
    public static void main(String[] args) throws Exception {
        Path work = Path.of(args[0]);
        Path nativeDir = work.resolve("native");
        Process process = Native.init(nativeDir.toFile()).get(Process.class);
        if (process.getProcessId() != ProcessHandle.current().pid()) {
            throw new AssertionError("Native process ID differs from the JVM process ID");
        }

        Path watched = Files.createDirectory(work.resolve("watched"));
        var queue = new LinkedBlockingQueue<FileWatchEvent>();
        var functions = FileEvents.init(nativeDir.toFile()).get(LinuxFileEventFunctions.class);
        var watcher = functions.newWatcher(queue).start(30, TimeUnit.SECONDS);
        try {
            watcher.startWatching(List.of(watched.toFile()));
            Files.writeString(watched.resolve("sample.txt"), "openRuyi");
            if (queue.poll(30, TimeUnit.SECONDS) == null) {
                throw new AssertionError("The native file watcher received no event");
            }
        } finally {
            watcher.shutdown();
            if (!watcher.awaitTermination(30, TimeUnit.SECONDS)) {
                throw new AssertionError("The native file watcher did not stop");
            }
        }
        System.out.println("Gradle native process lookup and file watching passed");
    }
}
