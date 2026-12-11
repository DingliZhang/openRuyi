// SPDX-License-Identifier: MulanPSL-2.0
package org.openruyi.buildprobe;

import java.nio.charset.StandardCharsets;
import org.apache.commons.lang3.StringUtils;

public final class BuildProbe {
    public static void main(String[] args) throws Exception {
        try (var data = BuildProbe.class.getResourceAsStream("/probe.txt")) {
            if (data == null) {
                throw new AssertionError("Missing JAR resource");
            }
            String resource = new String(data.readAllBytes(), StandardCharsets.UTF_8).strip();
            if (!StringUtils.reverse(resource).equals("openRuyi")) {
                throw new AssertionError("Unexpected resource contents: " + resource);
            }
        }
        System.out.println("Maven RPM probe OK");
    }
}
