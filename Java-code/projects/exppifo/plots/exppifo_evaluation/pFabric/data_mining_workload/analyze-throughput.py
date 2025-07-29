#!/usr/bin/python

# This python scripts extracts the data from the logs that we want to plot and outputs it in a format that gnuplot can
# later on represent.

# Theoretical plot number of combinations
#!/usr/bin/python
import math

if __name__ == '__main__':

########################################################################################################################

    # Mean global flow completion time vs. utilization pFabric
    lambdas = [4000, 6000, 10000, 15000, 22500, 37000, 60000]

    FCTs = [[0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0]]
    row = 0

    for x in lambdas:
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/TCP/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "less_100KB_throughput_mean_Gbps" in line:
#                FCTs[row][0]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/DCTCP/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "less_100KB_throughput_mean_Gbps" in line:
#                FCTs[row][1]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/PIFO/analysis/flow_completion.statistics"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "less_100KB_throughput_mean_Gbps" in line:
                FCTs[row][2]=line.split("=")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/SPPIFO/analysis/flow_completion.statistics"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "less_100KB_throughput_mean_Gbps" in line:
                FCTs[row][3]=line.split("=")[1].split("\n")[0]
                break
        r.close()
        
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/EXPPIFO/analysis/flow_completion.statistics"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "less_100KB_throughput_mean_Gbps" in line:
                FCTs[row][4]=line.split("=")[1].split("\n")[0]
                break
        r.close()
        row = row + 1

    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/pFabric_less_100KB_throughput_mean_Gbps.dat', 'w')
    w.write("#    TCP    DCTCP    PIFO    SPPIFO    EXPPIFO\n")
    w.write("3600   %s    %s    %s    %s    %s    \n" % (FCTs[0][0], FCTs[0][1], FCTs[0][2], FCTs[0][3], FCTs[0][4]))
    w.write("5200   %s    %s    %s    %s    %s    \n" % (FCTs[1][0], FCTs[1][1], FCTs[1][2], FCTs[1][3], FCTs[1][4]))
    w.write("7000   %s    %s    %s    %s    %s    \n" % (FCTs[2][0], FCTs[2][1], FCTs[2][2], FCTs[2][3], FCTs[2][4]))
    w.write("8900   %s    %s    %s    %s    %s    \n" % (FCTs[3][0], FCTs[3][1], FCTs[3][2], FCTs[3][3], FCTs[3][4]))
    w.write("11100   %s    %s    %s    %s    %s    \n" % (FCTs[4][0], FCTs[4][1], FCTs[4][2], FCTs[4][3], FCTs[4][4]))
    w.write("14150   %s    %s    %s    %s    %s    \n" % (FCTs[5][0], FCTs[5][1], FCTs[5][2], FCTs[5][3], FCTs[5][4]))
    w.write("19000   %s    %s    %s    %s    %s    \n" % (FCTs[6][0], FCTs[6][1], FCTs[6][2], FCTs[6][3], FCTs[6][4]))
    w.close()


########################################################################################################################

    # Mean global flow completion time vs. utilization pFabric
    lambdas = [4000, 6000, 10000, 15000, 22500, 37000, 60000]

    FCTs = [[0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0]]
    row = 0

    for x in lambdas:
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/TCP/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "geq_1MB_throughput_mean_Gbps" in line:
#                FCTs[row][0]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/DCTCP/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "geq_1MB_throughput_mean_Gbps" in line:
#                FCTs[row][1]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/PIFO/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "geq_1MB_throughput_mean_Gbps" in line:
#                FCTs[row][2]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/SPPIFO/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "geq_1MB_throughput_mean_Gbps" in line:
#                FCTs[row][3]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
        
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/EXPPIFO/analysis/flow_completion.statistics"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "geq_1MB_throughput_mean_Gbps" in line:
                FCTs[row][4]=line.split("=")[1].split("\n")[0]
                break
        r.close()
        row = row + 1

    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/pFabric_geq_1MB_throughput_mean_Gbps.dat', 'w')
    w.write("#    TCP    DCTCP    PIFO    SPPIFO    EXPPIFO\n")
    w.write("3600   %s    %s    %s    %s    %s    \n" % (FCTs[0][0], FCTs[0][1], FCTs[0][2], FCTs[0][3], FCTs[0][4]))
    w.write("5200   %s    %s    %s    %s    %s    \n" % (FCTs[1][0], FCTs[1][1], FCTs[1][2], FCTs[1][3], FCTs[1][4]))
    w.write("7000   %s    %s    %s    %s    %s    \n" % (FCTs[2][0], FCTs[2][1], FCTs[2][2], FCTs[2][3], FCTs[2][4]))
    w.write("8900   %s    %s    %s    %s    %s    \n" % (FCTs[3][0], FCTs[3][1], FCTs[3][2], FCTs[3][3], FCTs[3][4]))
    w.write("11100   %s    %s    %s    %s    %s    \n" % (FCTs[4][0], FCTs[4][1], FCTs[4][2], FCTs[4][3], FCTs[4][4]))
    w.write("14150   %s    %s    %s    %s    %s    \n" % (FCTs[5][0], FCTs[5][1], FCTs[5][2], FCTs[5][3], FCTs[5][4]))
    w.write("19000   %s    %s    %s    %s    %s    \n" % (FCTs[6][0], FCTs[6][1], FCTs[6][2], FCTs[6][3], FCTs[6][4]))
    w.close()

########################################################################################################################

    # Mean global flow completion time vs. utilization pFabric
    lambdas = [4000, 6000, 10000, 15000, 22500, 37000, 60000]

    FCTs = [[0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0],
            [0,0,0,0,0]]
    row = 0

    for x in lambdas:
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/TCP/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "all_throughput_mean_Gbps" in line:
#                FCTs[row][0]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/DCTCP/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "all_throughput_mean_Gbps" in line:
#                FCTs[row][1]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/PIFO/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "all_throughput_mean_Gbps" in line:
#                FCTs[row][2]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
#
#        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/SPPIFO/analysis/flow_completion.statistics"
#        r = open(file, 'r')
#        lines = r.readlines()
#        for i, line in enumerate(lines):
#            if "all_throughput_mean_Gbps" in line:
#                FCTs[row][3]=line.split("=")[1].split("\n")[0]
#                break
#        r.close()
        
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/EXPPIFO/analysis/flow_completion.statistics"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "all_throughput_mean_Gbps" in line:
                FCTs[row][4]=line.split("=")[1].split("\n")[0]
                break
        r.close()
        row = row + 1

    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/pFabric_all_throughput_mean_Gbps.dat', 'w')
    w.write("#    TCP    DCTCP    PIFO    SPPIFO    EXPPIFO\n")
    w.write("3600   %s    %s    %s    %s    %s    \n" % (FCTs[0][0], FCTs[0][1], FCTs[0][2], FCTs[0][3], FCTs[0][4]))
    w.write("5200   %s    %s    %s    %s    %s    \n" % (FCTs[1][0], FCTs[1][1], FCTs[1][2], FCTs[1][3], FCTs[1][4]))
    w.write("7000   %s    %s    %s    %s    %s    \n" % (FCTs[2][0], FCTs[2][1], FCTs[2][2], FCTs[2][3], FCTs[2][4]))
    w.write("8900   %s    %s    %s    %s    %s    \n" % (FCTs[3][0], FCTs[3][1], FCTs[3][2], FCTs[3][3], FCTs[3][4]))
    w.write("11100   %s    %s    %s    %s    %s    \n" % (FCTs[4][0], FCTs[4][1], FCTs[4][2], FCTs[4][3], FCTs[4][4]))
    w.write("14150   %s    %s    %s    %s    %s    \n" % (FCTs[5][0], FCTs[5][1], FCTs[5][2], FCTs[5][3], FCTs[5][4]))
    w.write("19000   %s    %s    %s    %s    %s    \n" % (FCTs[6][0], FCTs[6][1], FCTs[6][2], FCTs[6][3], FCTs[6][4]))
    w.close()
