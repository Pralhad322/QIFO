
## Control Plane
The `control plane` directory includes the control plane implementation of ExpPIFO, which is used to configure the Tofino switch for running experiments. 

## DPDK
The `dpdk` directory contains the DPDK code for generating and receiving packets by the sender and receiver. The client and server code must be compiled and executed separately. A Python script with default configurations is provided to replicate the experiments presented in the paper.  This part of the code is adapted on top of [AIFO](https://github.com/netx-repo/AIFO) DPDK implementation

**Note:** Ensure that your servers have sufficient CPU cores to meet the default settings before running the script.

## Source Code
The `src` directory contains the P4_16 implementation of ExpPIFO for Tofino 1 switches, based on SDE-9.11.0.
