package ch.ethz.systems.netbench.core.run;

public class MainFromIntelliJ {


        public static void main(String args[]) {

                /* web_search_workload + plots */

                // Figure 4: motivation experiments
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFOHadoop.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO10s.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO10s.properties", "window_size=5000"});

                /* Figure 5: experiment on the web_search_workload */
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze_packetDrops_PerQueue.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze-throughput.py", true);


                /* Figure 6: experiment on the data_mining_workload */

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/SPPIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/EXPPIFO.properties", "window_size=5000"});


                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops_PerQueue.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops_PerQueue-SPPIFO.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze_packetDrops.py", true);
                MainFromProperties.runCommand("python projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze-throughput.py", true);


                // Figure 8: experiments for large queue size with websearch workload
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/3600/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/5200/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/7000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/8900/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/11100/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/14150/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/19000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/3600/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/5200/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/7000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/8900/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/11100/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/14150/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi/19000/PIFO.properties"});
                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_infi/analyze.py", true);

                // Figure 9: experiments for large queue size with the datamining workload
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/4000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/6000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/10000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/15000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/22500/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/37000/EXPPIFO.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/60000/EXPPIFO.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/4000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/6000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/10000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/15000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/22500/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/37000/PIFO.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi/60000/PIFO.properties"});
                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/analyze.py", true);

                // No extra experiments is needed for Figures 10, 11, and 12


                // Figure 14. Experiments for websearch with varying window size
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_10w.properties", "window_size=10"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_1000w.properties", "window_size=1000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_2000w.properties", "window_size=2000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_5000w.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_10000w.properties", "window_size=10000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_100000w.properties", "window_size=100000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/3600/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/5200/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/7000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/8900/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/11100/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/14150/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_window/19000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_window/analyze.py", true);

                //  Figure 15: experiments data mining  for various window size
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_10w.properties", "window_size=10"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_10w.properties", "window_size=10"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_1000w.properties", "window_size=1000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_1000w.properties", "window_size=1000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_2000w.properties", "window_size=2000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_2000w.properties", "window_size=2000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_5000w.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_5000w.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_10000w.properties", "window_size=10000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_10000w.properties", "window_size=10000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_100000w.properties", "window_size=100000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_100000w.properties", "window_size=100000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/4000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/6000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/10000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/15000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/22500/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/37000/EXPPIFO_1000000w.properties", "window_size=1000000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_window/60000/EXPPIFO_1000000w.properties", "window_size=1000000"});

                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_window/analyze.py", true);


                // Figure 16: Experiments for different queue numbers
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/3600/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/5200/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/7000/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/8900/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/11100/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/14150/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/19000/EXPPIFO_4Q.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/3600/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/5200/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/7000/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/8900/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/11100/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/14150/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/19000/EXPPIFO_8Q.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/3600/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/5200/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/7000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/8900/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/11100/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/14150/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_Q/19000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_Q/analyze.py", true);


                // Figure 17:  Experiments for datamining workload with different queue size - window=5000
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/4000/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/6000/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/10000/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/15000/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/22500/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/37000/EXPPIFO_4Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/60000/EXPPIFO_4Q.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/4000/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/6000/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/10000/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/15000/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/22500/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/37000/EXPPIFO_8Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/60000/EXPPIFO_8Q.properties", "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/4000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/6000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/10000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/15000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/22500/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/37000/EXPPIFO_16Q.properties", "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_Q/60000/EXPPIFO_16Q.properties", "window_size=5000"});

                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_Q/analyze.py", true);


//                //     Experiments for 8 queues - window=5000
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/4000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/6000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/10000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/22500/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/37000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/60000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/analyze.py", true);

//
//                // Experiments for 8 queues
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/5200/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/7000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/11100/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/14150/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/19000/EXPPIFO.properties" , "window_size=5000"});
//                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/analyze.py", true);


                /* Figure 13a: Fairness: FCT statistics for all flows at different loads, over the web search workload */

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/PIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/PIFOWFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/SPPIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/3600/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/AFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/AFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/PIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/PIFOWFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/SPPIFOWFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/5200/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/AFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/AFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/PIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/PIFOWFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/SPPIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/SPPIFOWFQ_32.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/7000/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/AFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/PIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/8900/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/PIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/SPPIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/11100/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/PIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/SPPIFOWFQ_8.properties" });
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/14150/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/TCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/DCTCP.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/PIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/19000/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                /* Figure 13b: Fairness: FCT statistics for all flows at different loads, when the number of queues is modified */

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_16.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_24.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/3600/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_16.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_24.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/7000/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                 MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_16.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_24.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/11100/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_16.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_24.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/14150/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/AFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/PIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_8.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_16.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_24.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/SPPIFOWFQ_32.properties"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_8.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_16.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_24.properties" , "window_size=5000"});
                MainFromProperties.main(new String[]{"projects/exppifo/runs/exppifo_evaluation/fairness/web_search_workload/queue_analysis/19000/EXPPIFOWFQ_32.properties" , "window_size=5000"});

                MainFromProperties.runCommand("python3.9 projects/exppifo/plots/exppifo_evaluation/fairness/analyze.py", true);
        }
}