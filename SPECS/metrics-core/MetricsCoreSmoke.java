/*
 * SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
 * SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
 * SPDX-FileContributor: Dingli Zhang <dingli@iscas.ac.cn>
 *
 * SPDX-License-Identifier: MulanPSL-2.0
 */

import com.codahale.metrics.Counter;
import com.codahale.metrics.DefaultSettableGauge;
import com.codahale.metrics.Gauge;
import com.codahale.metrics.Histogram;
import com.codahale.metrics.Meter;
import com.codahale.metrics.MetricRegistry;
import com.codahale.metrics.Timer;

public class MetricsCoreSmoke {
    public static void main(String[] args) throws ReflectiveOperationException {
        if (!DefaultSettableGauge.class.getConstructor(Object.class).getParameters()[0].isNamePresent()) {
            throw new AssertionError("Metrics constructor parameter metadata is missing");
        }

        MetricRegistry registry = new MetricRegistry();
        Counter counter = registry.counter("count");
        counter.inc(3);
        counter.dec();
        registry.register("gauge", (Gauge<Long>) counter::getCount);

        Histogram histogram = registry.histogram("histogram");
        histogram.update(5);
        histogram.update(11);

        Meter meter = registry.meter("meter");
        meter.mark(3L);

        Timer timer = registry.timer("timer");
        try (Timer.Context context = timer.time()) {
            if (registry.getGauges().get("gauge").getValue().equals(2L)
                    && histogram.getSnapshot().getMax() == 11
                    && meter.getCount() == 3) {
                counter.inc();
            }
        }

        if (counter.getCount() != 3 || timer.getCount() != 1) {
            throw new AssertionError("Unexpected metrics from the registry");
        }
    }
}
