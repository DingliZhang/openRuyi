// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import com.github.luben.zstd.Zstd;
import com.github.luben.zstd.ZstdInputStream;
import com.github.luben.zstd.ZstdOutputStream;
import com.github.luben.zstd.util.ZstdVersion;
import java.io.ByteArrayOutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;

public class ZstdSmoke {
    public static void main(String[] args) throws Exception {
        if (!ZstdVersion.VERSION.equals(args[0])) {
            throw new AssertionError("unexpected JNI version " + ZstdVersion.VERSION);
        }

        Path fixtures = Path.of("src/test/resources");
        byte[] input = Files.readAllBytes(fixtures.resolve("xml"));
        ByteArrayOutputStream encoded = new ByteArrayOutputStream();
        try (ZstdOutputStream zstd = new ZstdOutputStream(encoded).setWorkers(2)) {
            zstd.write(input);
        }
        if (!Arrays.equals(input, Zstd.decompress(encoded.toByteArray(), input.length))) {
            throw new AssertionError("Zstandard round trip failed");
        }

        for (String version : new String[] {"04", "05", "06", "07"}) {
            try (ZstdInputStream zstd =
                    new ZstdInputStream(Files.newInputStream(fixtures.resolve("xml_v" + version + ".zst")))) {
                if (!Arrays.equals(input, zstd.readAllBytes())) {
                    throw new AssertionError("legacy Zstandard frame v0." + version + " failed");
                }
            }
        }
        System.out.println("Zstandard JNI round trip and legacy frames v0.4 through v0.7 passed");
    }
}
