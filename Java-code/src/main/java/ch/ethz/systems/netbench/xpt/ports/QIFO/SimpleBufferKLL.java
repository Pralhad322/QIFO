package ch.ethz.systems.netbench.xpt.ports.QIFO;

import java.util.ArrayList;
import java.util.List;

class KLLSketch {
    private final int capacity;
    private final List<Integer> compactor;
    private double p0d, p1d, p2d, p3d, p4d, p5d, p6d;
    private int min = Integer.MAX_VALUE;
    private int max = Integer.MIN_VALUE;
    private final double emaAlpha;
    private final boolean enableEMA;

    public KLLSketch(int capacity, double emaAlpha) {
        this.capacity = capacity;
        this.compactor = new ArrayList<>();
        this.emaAlpha = emaAlpha;
        this.enableEMA = emaAlpha >= 0.0 && emaAlpha <= 1.0;
    }

    public void insert(int value) {
        compactor.add(value);
        min = Math.min(min, value);
        max = Math.max(max, value);
        if (compactor.size() > capacity) {
            cacheQuantiles();
        }
    }

    private void cacheQuantiles() {
        if (compactor.isEmpty()) {
            return;
        }
        double localMin = Double.POSITIVE_INFINITY;
        double localMax = Double.NEGATIVE_INFINITY;
        for (Integer v : compactor) {
            if (v == null) continue;
            if (v < localMin) localMin = v;
            if (v > localMax) localMax = v;
        }
        if (localMin == Double.POSITIVE_INFINITY) {
            return;
        }
        if (localMax <= localMin) {
            localMax = localMin + 1.0;
        }
        int dynamicBins = Math.min(512, Math.max(64, (int) Math.sqrt(compactor.size())));
        int[] bins = new int[dynamicBins];

        for (Integer v : compactor) {
            if (v == null) continue;
            int idx = (int) Math.floor((v - localMin) / (localMax - localMin) * (dynamicBins - 1));
            idx = Math.max(0, Math.min(idx, dynamicBins - 1));
            bins[idx]++;
        }

        int total = compactor.size();
        double[] samples = new double[7];

        for (int i = 1; i <= 7; i++) {
            double q = ((double) i) / 8.0;
            samples[i - 1] = sampleFromBins(q, bins, dynamicBins, total, localMin, localMax);
        }

        double[] psd = new double[]{p0d, p1d, p2d, p3d, p4d, p5d, p6d};
        for (int i = 0; i < 7; i++) {
            double sample = samples[i];
            psd[i] = enableEMA ? emaAlpha * psd[i] + (1.0 - emaAlpha) * sample : sample;
        }
        for (int i = 1; i < 7; i++) {
            psd[i] = Math.max(psd[i], psd[i - 1]);
        }

        p0d = psd[0]; p1d = psd[1]; p2d = psd[2]; p3d = psd[3]; p4d = psd[4]; p5d = psd[5]; p6d = psd[6];

        compactor.clear();
    }

    private static double sampleFromBins(double q, int[] bins, int BINS, int total, double localMin, double localMax) {
        int target = (int) Math.round(q * total);
        target = Math.max(1, target);
        int cum = 0;
        for (int bi = 0; bi < BINS; bi++) {
            cum += bins[bi];
            if (cum >= target) {
                double left = localMin + (double) bi / BINS * (localMax - localMin);
                double right = localMin + (double) (bi + 1) / BINS * (localMax - localMin);
                return (left + right) / 2.0;
            }
        }
        return localMax;
    }

    public int getQueueIndex(int value) {
        if (Double.isNaN(p0d)) return 0;
        if (value <= p0d) return 0;
        if (value <= p1d) return 1;
        if (value <= p2d) return 2;
        if (value <= p3d) return 3;
        if (value <= p4d) return 4;
        if (value <= p5d) return 5;
        if (value <= p6d) return 6;
        return 7;
    }
}