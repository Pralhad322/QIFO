
# ExpPIFO: Analysis and performance evaluation (Simulation)

## Quick start

Run `./run_experiments.sh` to compile and execute all simulations. This will generate the plots used in the paper.
* **Running simulations for Figures 8 and 9**  
  These experiments use very large buffer sizes and require 4GB of JVM heap memory. Otherwise, the numbers generated for running the simulation with a huge queue size will not match those in the paper. *Tested on macOS and Linux.* 

  - Check your JVM heap size:  
    ```bash
    java -XX:+PrintFlagsFinal -version | grep HeapSize
    ```  

  - If `MaxHeapSize` is 4GB, the experiments will run without issue. To check if the `MaxHeapSize` 4GB, you can divide the number shown for this parameter after running this command to (1024*1024*1024). 

  - If not, lower the value of `output_port_max_size_packets` to 26843-- which specifies how many packets can be put in the queue, in the properties files located at:  
    - `projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload_infi`  
    - `projects/exppifo/runs/exppifo_evaluation/pFabric/data_mining_workload_infi`

## How to build and run ExpPIFO

#### 1. Software dependencies

* **Java 8:** Version 8 of Java; both Oracle JDK and OpenJDK are supported and produce under that same seed deterministic results. Additionally the project uses the **Apache Maven** software project management and comprehension tool (version 3+).

* **Python 3:** Recent version of Python 3 for analysis; be sure you can globally run `python3 <script.py>`. Packge required: matplotlib. You can install them via pip.

#### 2. Building

Build the executable `NetBench.jar` by using the following maven command:
```
mvn clean compile assembly:single
```

#### 3. Running

1. You can execute a demo run by using the following command:
    ```
    java -jar -ea NetBench.jar projects/exppifo/runs/exppifo_evaluation/pFabric/web_search_workload/3600/EXPPIFO.properties window_size=5000
    ``` 
  **Please avoid opening multiple terminals and running multiple figures concurrently, as overlapping temp file paths may cause conflicts. Ensure you have sufficient disk space for the experiments, as the `temp` directory can grow significantly depending on the number of simulations.**

2. After running the experiments, the log files are saved in the `./temp/exppifo/exppifo_evaluation` folder

3. If you have python 3 installed, you can view calculated statistics about flow completion and port utilization (e.g. mean FCT, 99th %-tile port utilization, ....) in the `./temp/exppifo/.../analysis` folder

4. The plotable statistics will be stored in the `./projects/exppifo/plots` folder after running the experiments.

5. We provide a script within each directory to plot the figures of the paper in `pdf` format.

#### 4. Running time

The running time of the experiments depends on the machine you use and can vary a lot for each run.

## Software structure

There are three sub-packages in [*netbench*](https://github.com/nsg-ethz/sp-pifo): (a) core, containing core functionality, (b) ext (extension), which contains functionality implemented and quite thoroughly tested, and (c) xpt (experimental), which contains functionality not yet as thoroughly tested but reasonably vetted and assumed to be correct for the usecase it was written for.

The framework is written based on five core components:
1. **Network device**: abstraction of a node, can be a server (has a transport layer) or merely function as switch (no transport layer);
2. **Transport layer**: maintains the sockets for each of the flows that are started at the network device and for which it is the destination;
3. **Intermediary**: placed between the network device and transport layer, is able to modify each packet before arriving at the transport layer and after leaving the transport layer;
4. **Link**: quantifies the capabilities of the physical link, which the output port respects;
5. **Output port**: models output ports and their queueing behavior.

Look into `ch.ethz.systems.netbench.ext.demo` for an impression how to extend the framework.  If you've written an extension, it is necessary to add it in its respective selector in `ch.ethz.systems.netbench.run`. If you've added new properties, be sure to add them in the `ch.ethz.systems.netbench.config.BaseAllowedProperties` class.

More information about the framework can be found in the thesis located at [https://www.research-collection.ethz.ch/handle/20.500.11850/156350](https://www.research-collection.ethz.ch/handle/20.500.11850/156350) (section 4.2: NetBench: Discrete Packet Simulator).

---

## Remarks

#### General remarks about structure

1. Make sure you understand and ran through the Getting Started section above.

2. All the generated files by ExpPIFO are placed within the `./projects/exppifo` folder and you can check it for further details.

* **Run configurations**:  To run each experiment, you need to have a configuration file that specifies the settings for that run. Each run's configuration files are in the `./projects/exppifo/runs` directory. We overwrite some of the configuration parameters in the `MainFromIntelliJ` files located in the `./src/main/java/ch/ethz/systems/netbench/core/run` directory to pass the `window_size` when running the ExpPIFO simulations.

* **Output simulations**: The output of the runs are written to the `./temp/exppifo` folder. This directory is useful when you want to run experiments for one of the algorithms and check its impact on the performance.

* **Result analysis**: The scripts used to analyze the simulation results, `analyze.py`, and to generate the paper plots, `python` scripts, are placed in the `./projects/sppifo/plots` folder, under the same organizational structure:

   * `./project/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload` contains the results for Figure 5.
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload` contains the results for Figure 6.
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_infi` contains the results for Figure 8.
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi` contains the results for Figure 9.
   * `./project/exppifo/plots/exppifo_evaluation/fairness/web_search_workload ` contains the results for Figure 13.
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_window` contains the results for Figure 14.
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_window` contains the results for Figure 15.   
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload_Q` contains the results for Figure 16.
   * `./project/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_Q` contains the results for Figure 17.
   
 * **Output simulations**: Simulation results are saved in the `./temp/exppifo` directory. The output is organized into the following subfolders:

    * `./temp/exppifo/exppifo_analysis`
    * `./temp/exppifo/exppifo_evaluation`  

* **Main file to run the simulations**: You can run all experiments using the `MainFromIntelliJ.java` file in `src/main/java/ch/ethz/systems/netbench/core/run`. The duration of each experiment is one second, but depending on the link capacity and the amount of generated traffic, the actual runtime may vary. When you run this file, NetBench will simulate the scenarios defined in `./projects/exppifo/runs` and store the output in `./temp/exppifo/`. The results of those runs will be saved in `./projects/exppifo/plots` as plots, along with the data used to generate them.


   * Pro tip: Just import the `pom.xml` file to your favorite SDK (we used [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)), which provides all the configuration for the Maven project.

#### Extensions to the original [NetBench](https://github.com/ndal-eth/netbench) and [SPPIFO](https://github.com/nsg-ethz/SP-PIFO)

We utilize SPPIFO's extensions to the original NetBench simulator. Details about those extensions in the following lines.

* **Output ports and transport layers**: They can be found within the *xpt (experimental)* sub-package in the main source code of the simulator (i.e., `src.main.java.ch.ethz.systems.netbench.xpt`). In particular:

   * `xpt/exppifo/ports` contains the implementations of the scheduling algorithms used on our simulations (e.g., PIFO, SP-PIFO, and ExpPIFO). These algorithms are not available in the original version of NetBench.
   * `core/config/exceptions/BaseAllowedProperties` and `core/config/run/traffic/InfrastructureSelector` contain the configuration parameters which are required to use those output ports and transport layers. 

