// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-License-Identifier: MulanPSL-2.0

import openruyi.probe.WireProbe.Record;

class RuntimeSmoke {
    public static void main(String[] args) throws Exception {
        Record message = Record.newBuilder().setName("openRuyi").setCount(33).build();
        Record decoded = Record.parseFrom(message.toByteArray());
        if (!message.equals(decoded) || !decoded.getName().equals("openRuyi")) {
            throw new AssertionError(decoded);
        }
        System.out.println("Protobuf 33 generated Java round-trip OK");
    }
}
