#!/bin/bash

# Java Simulation Executions
JAR="NetBench.jar"
JAVA_CMD="java -jar -ea $JAR"

mvn clean compile assembly:single

# Wrapper for invoking simulations
eval_sim() {
  if [ $# -eq 2 ]; then
    $JAVA_CMD "$1" "$2"
  else
    $JAVA_CMD "$1"
  fi
}

# -------- Figure 4 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFOHadoop.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO10s.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO10s.properties window_size=5000

# -------- Figure 5 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/QIFO.properties

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops_PerQueue_PIFO.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops_PerQueue-EXPIFO.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops_PerQueue-SP-PIFO.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops_PerQueue_QIFO.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze-throughput.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/FCT-sep.py

# -------- Figure 6 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/SPPIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/EXPPIFO.properties window_size=5000
eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/QIFO.properties

python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops_PerQueue.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops_PerQueue-SPPIFO.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze-throughput.py
python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/FCT-sep.py

# -------- Figure 8 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/3600/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/5200/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/7000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/8900/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/11100/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/14150/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/19000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/3600/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/5200/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/7000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/8900/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/11100/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/14150/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/19000/EXPPIFO.properties window_size=5000

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_infi/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_infi/FCT.py

# -------- Figure 9 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/4000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/6000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/10000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/15000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/22500/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/37000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/60000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/4000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/6000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/10000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/15000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/22500/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/37000/EXPPIFO.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/60000/EXPPIFO.properties window_size=5000

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/FCT.py

# # -------- Figure 14 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_10w.properties window_size=10

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_1000w.properties window_size=1000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_2000w.properties window_size=2000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_5000w.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_10000w.properties window_size=10000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_100000w.properties window_size=100000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_1000000w.properties window_size=1000000

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_window/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_window/FCT-sep_w.py

# -------- Figure 15 --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_10w.properties window_size=10
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_10w.properties window_size=10

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_1000w.properties window_size=1000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_1000w.properties window_size=1000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_2000w.properties window_size=2000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_2000w.properties window_size=2000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_5000w.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_5000w.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_10000w.properties window_size=10000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_10000w.properties window_size=10000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_100000w.properties window_size=100000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_100000w.properties window_size=100000

# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_1000000w.properties window_size=1000000
# eval_sim projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_1000000w.properties window_size=1000000

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_window/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_window/FCT-sep_w.py

# -------- Figure 16 --------
# Queue size 4Q
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/3600/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/5200/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/7000/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/8900/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/11100/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/14150/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/19000/EXPPIFO_4Q.properties window_size=5000

# # Queue size 8Q
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/3600/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/5200/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/7000/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/8900/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/11100/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/14150/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/19000/EXPPIFO_8Q.properties window_size=5000

# # Queue size 16Q
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/3600/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/5200/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/7000/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/8900/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/11100/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/14150/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/19000/EXPPIFO_16Q.properties window_size=5000

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_Q/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_Q/FCT_Q.py

# Figure 17: Experiments for datamining workload with different queue size - window=5000

# # Queue size 4Q
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/4000/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/6000/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/10000/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/15000/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/22500/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/37000/EXPPIFO_4Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/60000/EXPPIFO_4Q.properties window_size=5000

# # Queue size 8Q
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/4000/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/6000/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/10000/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/15000/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/22500/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/37000/EXPPIFO_8Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/60000/EXPPIFO_8Q.properties window_size=5000

# # Queue size 16Q
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/4000/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/6000/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/10000/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/15000/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/22500/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/37000/EXPPIFO_16Q.properties window_size=5000
# java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/60000/EXPPIFO_16Q.properties window_size=5000

# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_Q/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_Q/FCT_Q.py

# -------- Figure 13a --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/QIFO.properties

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/DCTCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/TCP.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/PIFO.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/EXPPIFOWFQ_32.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/QIFO.properties

# python3 projects/exppifo/plots/exppifo_evaluation/fairness/analyze.py
# python3 projects/exppifo/plots/exppifo_evaluation/fairness/web_search_workload/fairness.py


# -------- Figure 13b --------
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_32.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/5200/EXPPIFOWFQ_32.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_32.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/8900/EXPPIFOWFQ_32.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_32.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_32.properties window_size=5000

# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/PIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/PIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/PIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/PIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_8.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_16.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_24.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_32.properties
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_8.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_16.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_24.properties window_size=5000
# eval_sim projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_32.properties window_size=5000

# python3 projects/exppifo/plots/exppifo_evaluation/fairness/web_search_workload/fairness-afq.py