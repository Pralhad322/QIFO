## Plot CDF Notice

The output files required to generate the plots in Figure 4 (b,c,d) are quite large—each approximately **8GB** in size. To keep this repository lightweight and accessible, we have chosen **to upload** these output files [here](https://doi.org/10.5281/zenodo.17052725).

If you wish to reproduce the results and generate the plots yourself, please run the following commands to generate the necessary data:

```bash
java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFOHadoop.properties window_size=5000

java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/8900/EXPPIFO10s.properties window_size=5000

java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload/15000/EXPPIFO10s.properties window_size=5000
