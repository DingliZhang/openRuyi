// SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
// SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
// SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
//
// SPDX-License-Identifier: MulanPSL-2.0

import com.google.protobuf.Descriptors.Descriptor;
import com.google.protobuf.Descriptors.EnumDescriptor;
import com.google.protobuf.Descriptors.GenericDescriptor;
import com.google.protobuf.WireFormat;
import io.opentelemetry.proto.collector.logs.v1.ExportLogsServiceRequest;
import io.opentelemetry.proto.collector.metrics.v1.ExportMetricsServiceRequest;
import io.opentelemetry.proto.collector.profiles.v1development.ExportProfilesServiceRequest;
import io.opentelemetry.proto.collector.trace.v1.ExportTraceServiceRequest;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashSet;
import java.util.Locale;
import java.util.Set;

// Implement the SDK's ProtoFieldsWireHandler using the distribution's OTLP descriptors.
class GenerateOtlpFields {
    private static final Set<GenericDescriptor> types = new LinkedHashSet<>();

    private static void collect(Descriptor message) {
        if (!types.add(message)) {
            return;
        }
        for (var field : message.getFields()) {
            switch (field.getJavaType()) {
                case MESSAGE -> collect(field.getMessageType());
                case ENUM -> types.add(field.getEnumType());
            }
        }
    }

    private static void emit(GenericDescriptor type, PrintWriter out, boolean nested) {
        out.printf("public %sfinal class %s {%n", nested ? "static " : "", type.getName());
        if (type instanceof Descriptor message) {
            for (var field : message.getFields()) {
                // The SDK marshals repeated proto3 fields as length-delimited data.
                int wireType = field.isRepeated() ? WireFormat.WIRETYPE_LENGTH_DELIMITED
                                                  : field.getLiteType().getWireType();
                int tag = (field.getNumber() << 3) | wireType;
                out.printf("public static final ProtoFieldInfo %s = ProtoFieldInfo.create(%d, %d, \"%s\");%n",
                           field.getName().toUpperCase(Locale.ROOT), field.getNumber(), tag, field.getJsonName());
            }
            for (var child : message.getNestedTypes()) {
                emit(child, out, true);
            }
            for (var child : message.getEnumTypes()) {
                emit(child, out, true);
            }
        } else if (type instanceof EnumDescriptor enumeration) {
            for (var value : enumeration.getValues()) {
                out.printf("public static final ProtoEnumInfo %s = ProtoEnumInfo.create(%d, \"%s\");%n",
                           value.getName(), value.getNumber(), value.getName());
            }
        }
        out.println("}");
    }

    public static void main(String[] args) throws Exception {
        collect(ExportLogsServiceRequest.getDescriptor());
        collect(ExportMetricsServiceRequest.getDescriptor());
        collect(ExportProfilesServiceRequest.getDescriptor());
        collect(ExportTraceServiceRequest.getDescriptor());
        for (var type : types) {
            if (type instanceof Descriptor message && message.getContainingType() != null ||
                type instanceof EnumDescriptor enumeration && enumeration.getContainingType() != null) {
                continue;
            }
            var pkg = type.getFile().getOptions().getJavaPackage() + ".internal";
            var dir = Files.createDirectories(Path.of(args[0], pkg.replace('.', '/')));
            try (var out = new PrintWriter(Files.newBufferedWriter(dir.resolve(type.getName() + ".java")))) {
                out.printf("package %s;%n", pkg);
                out.println("import io.opentelemetry.exporter.internal.marshal.ProtoEnumInfo;");
                out.println("import io.opentelemetry.exporter.internal.marshal.ProtoFieldInfo;");
                emit(type, out, false);
                if (out.checkError()) {
                    throw new java.io.IOException("Cannot write " + type.getFullName());
                }
            }
        }
    }
}
