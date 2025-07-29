#!/bin/bash

# Java Simulation Executions
JAR="NetBench.jar"
JAVA_CMD="java -jar -ea $JAR"

# Wrapper for invoking simulations
eval_sim() {
  if [ $# -eq 2 ]; then
    $JAVA_CMD "$1" "$2"
  else
    $JAVA_CMD "$1"
  fi
}

# Wrapper for Python3.9 plotting
eval_plot() {
  python3.9 "$1"
}

# -------- Figure 4 --------
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFOHadoop.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO10s.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO10s.properties window_size=5000

# -------- Figure 5 --------
for rate in 3600 5200 7000 8900 11100 14150 19000; do
  for algo in DCTCP TCP PIFO SPPIFO; do
    eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/${rate}/${algo}.properties
  done
  eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/${rate}/EXPPIFO.properties window_size=5000
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops_PerQueue.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze-throughput.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze-throughput.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/FCT-sep.py

# -------- Figure 6 --------
for rate in 4000 6000 10000 15000 22500 37000 60000; do
  for algo in DCTCP TCP PIFO SPPIFO; do
    eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/${rate}/${algo}.properties
  done
  eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/${rate}/EXPPIFO.properties window_size=5000
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops_PerQueue.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops_PerQueue-SPPIFO.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze-throughput.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/FCT-sep.py

# -------- Figure 8 --------
for rate in 3600 5200 7000 8900 11100 14150 19000; do
  eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/${rate}/EXPPIFO.properties window_size=5000
  eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/${rate}/PIFO.properties
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_infi/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_infi/FCT.py

# -------- Figure 9 --------
for rate in 4000 6000 10000 15000 22500 37000 60000; do
  eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/${rate}/EXPPIFO.properties window_size=5000
  eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/${rate}/PIFO.properties
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/FCT.py

# -------- Figure 14 --------
for w in 10 1000 2000 5000 10000 100000 1000000; do
  for rate in 3600 5200 7000 8900 11100 14150 19000; do
    eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/${rate}/EXPPIFO_${w}w.properties window_size=${w}
  done
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_window/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_window/FCT-sep_w.py

# -------- Figure 15 --------
for w in 10 1000 2000 5000 10000 100000 1000000; do
  for rate in 4000 6000 10000 15000 22500 37000 60000; do
    eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/${rate}/EXPPIFO_${w}w.properties window_size=${w}
  done
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_window/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_window/FCT-sep_w.py

# -------- Figure 16 --------
QUEUE_COUNTS=(4Q 8Q 16Q)
for q in "${QUEUE_COUNTS[@]}"; do
  for w in 3600 5200 7000 8900 11100 14150 19000;; do
    echo "Running: $w $q"
    java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/${w}/EXPPIFO_${q}.properties window_size=5000
  done
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_Q/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_Q/FCT_Q.py

# Figure 17: Experiments for datamining workload with different queue size - window=5000

for q in "${QUEUE_COUNTS[@]}"; do
  for w in 4000 6000 10000 15000 22500 37000 60000"; do
    echo "Running: $w $q"
    java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/${w}/EXPPIFO_${q}.properties window_size=5000
  done
done

eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_Q/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_Q/FCT_Q.py

# -------- Figure 13a --------
for rate in 3600 5200 7000 8900 11100 14150 19000; do
  for algo in DCTCP TCP PIFO SPPIFOWFQ_8 SPPIFOWFQ_32  AFQ_8 AFQ_32; do
    eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/${rate}/${algo}.properties
  done
  eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/${rate}/EXPPIFOWFQ_8.properties window_size=5000
  eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/${rate}/EXPPIFOWFQ_32.properties window_size=5000
done

eval_plot projects/exppifo/plots/exppifo_evaluation/fairness/analyze.py
eval_plot projects/exppifo/plots/exppifo_evaluation/fairness/web_search_workload/fairness.py


# -------- Figure 13b --------
for rate in 3600 5200 7000 8900 11100 14150 19000; do
  for algo in PIFOWFQ SPPIFOWFQ AFQ; do
    for q in 8 16 24 32; do
    eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/${rate}/${algo}_${q}.properties
  done
  eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/${rate}/EXPPIFOWFQ__${q}.properties window_size=5000
done
eval_plot projects/exppifo/plots/exppifo_evaluation/fairness/web_search_workload/fairness-afq.py
