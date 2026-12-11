/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
 *
 * SPDX-License-Identifier: MulanPSL-2.0
 */

import com.codahale.metrics.JmxReporter;
import com.codahale.metrics.MetricRegistry;
import com.codahale.metrics.graphite.GraphiteRabbitMQ;
import com.codahale.metrics.health.HealthCheck;
import com.codahale.metrics.json.HealthCheckModule;
import com.codahale.metrics.json.MetricsModule;
import com.codahale.metrics.jvm.FileDescriptorRatioGauge;
import com.codahale.metrics.jvm.MemoryUsageGaugeSet;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.lang.management.ManagementFactory;
import java.util.concurrent.TimeUnit;
import javax.management.ObjectName;

public class Metrics3Smoke {
    public static void main(String[] args) throws Exception {
        MetricRegistry registry = new MetricRegistry();
        registry.counter("requests").inc(3);
        registry.registerAll(new MemoryUsageGaugeSet());

        ObjectMapper mapper = new ObjectMapper()
                .registerModule(new MetricsModule(TimeUnit.SECONDS, TimeUnit.MILLISECONDS, false))
                .registerModule(new HealthCheckModule());
        if (mapper.valueToTree(registry).at("/counters/requests/count").asInt() != 3
                || !mapper.valueToTree(HealthCheck.Result.healthy()).path("healthy").asBoolean()
                || !registry.getGauges().containsKey("heap.used")) {
            throw new AssertionError("Metrics 3 JVM gauges and JSON reporting");
        }

        double descriptorRatio = new FileDescriptorRatioGauge().getValue();
        if (!(descriptorRatio >= 0.0 && descriptorRatio <= 1.0)) {
            throw new AssertionError("Metrics 3 Unix file descriptor ratio");
        }

        try (JmxReporter reporter = JmxReporter.forRegistry(registry).inDomain("org.openruyi.metrics3").build()) {
            reporter.start();
            Object count = ManagementFactory.getPlatformMBeanServer().getAttribute(
                    new ObjectName("org.openruyi.metrics3:name=requests"), "Count");
            if (!Long.valueOf(3).equals(count)) {
                throw new AssertionError("Metrics 3 JMX counter");
            }
        }

        GraphiteRabbitMQ rabbitmq = new GraphiteRabbitMQ("localhost", 5672, "guest", "guest", "metrics");
        if (rabbitmq.getFailures() != 0) {
            throw new AssertionError("Metrics 3 RabbitMQ sender initialization");
        }
    }
}
