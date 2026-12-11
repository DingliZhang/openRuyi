// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import com.google.protobuf.util.JsonFormat;
import openruyi.probe.WireProbe.Record;

class JsonSmoke {
    public static void main(String[] args) throws Exception {
        Record message = Record.newBuilder().setName("openRuyi").setCount(33).build();
        String json = JsonFormat.printer().omittingInsignificantWhitespace().print(message);
        if (!json.equals("{\"name\":\"openRuyi\",\"count\":33}")) {
            throw new AssertionError(json);
        }
        Record.Builder builder = Record.newBuilder();
        JsonFormat.parser().merge(json, builder);
        if (!message.equals(builder.build())) {
            throw new AssertionError(builder);
        }
        System.out.println("Protobuf 33 generated Java JSON round-trip OK");
    }
}
