// SPDX-License-Identifier: MulanPSL-2.0
package org.openruyi.buildprobe;

import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;

public final class BuildProbe {
    public static String readResource() throws IOException {
        try (InputStream stream = BuildProbe.class.getResourceAsStream("/probe.txt")) {
            if (stream == null) {
                throw new IOException("Maven did not copy probe.txt");
            }
            return new String(stream.readAllBytes(), StandardCharsets.UTF_8).strip();
        }
    }
}
