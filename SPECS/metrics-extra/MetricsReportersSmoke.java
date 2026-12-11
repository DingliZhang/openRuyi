/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
 *
 * SPDX-License-Identifier: MulanPSL-2.0
 */

import com.codahale.metrics.MetricRegistry;
import com.codahale.metrics.graphite.GraphiteRabbitMQ;
import com.codahale.metrics.graphite.GraphiteReporter;
import com.codahale.metrics.graphite.GraphiteSender;
import com.codahale.metrics.health.HealthCheck;
import com.codahale.metrics.jmx.JmxReporter;
import com.codahale.metrics.json.HealthCheckModule;
import com.codahale.metrics.json.MetricsModule;
import com.codahale.metrics.jvm.JvmAttributeGaugeSet;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.lang.management.ManagementFactory;
import java.util.HashMap;
import java.util.Map;
import java.util.concurrent.TimeUnit;
import javax.management.ObjectName;

public class MetricsReportersSmoke {
    public static void main(String[] args) throws Exception {
        check(JmxReporter.class.getMethod("forRegistry", MetricRegistry.class).getParameters()[0].isNamePresent(),
                "JMX reporter parameter metadata");

        MetricRegistry registry = new MetricRegistry();
        registry.counter("requests").inc(4);
        registry.registerAll(new JvmAttributeGaugeSet());
        check(registry.getGauges().containsKey("uptime"), "JVM uptime gauge is missing");

        ObjectMapper mapper = new ObjectMapper()
                .registerModule(new MetricsModule(TimeUnit.SECONDS, TimeUnit.MILLISECONDS, false))
                .registerModule(new HealthCheckModule());
        check(mapper.valueToTree(registry).at("/counters/requests/count").asInt() == 4, "JSON counter");
        check(mapper.valueToTree(HealthCheck.Result.healthy()).path("healthy").asBoolean(), "JSON health result");

        try (JmxReporter reporter = JmxReporter.forRegistry(registry).inDomain("org.openruyi.metrics").build()) {
            reporter.start();
            Object count = ManagementFactory.getPlatformMBeanServer().getAttribute(
                    new ObjectName("org.openruyi.metrics:type=counters,name=requests"), "Count");
            check(Long.valueOf(4).equals(count), "JMX counter");
        }

        RecordingSender sender = new RecordingSender();
        try (GraphiteReporter reporter = GraphiteReporter.forRegistry(registry).prefixedWith("smoke").build(sender)) {
            reporter.report();
        }
        check("4".equals(sender.values.get("smoke.requests.count")), "Graphite counter");

        GraphiteRabbitMQ rabbitmq = new GraphiteRabbitMQ("localhost", 5672, "guest", "guest", "metrics");
        check(rabbitmq.getFailures() == 0, "RabbitMQ sender initialization");
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
    }

    private static class RecordingSender implements GraphiteSender {
        private final Map<String, String> values = new HashMap<>();
        private boolean connected;

        public void connect() {
            connected = true;
        }

        public void send(String name, String value, long timestamp) {
            values.put(name, value);
        }

        public void flush() {}

        public boolean isConnected() {
            return connected;
        }

        public int getFailures() {
            return 0;
        }

        public void close() {
            connected = false;
        }
    }
}
