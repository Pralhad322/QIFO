#!/usr/bin/python

# This python scripts extracts the data from the logs that we want to plot and outputs it in a format that gnuplot can
# later on represent.

# Theoretical plot number of combinations
#!/usr/bin/python
import math

if __name__ == '__main__':

########################################################################################################################

    # Mean global flow completion time vs. utilization pFabric
    lambdas = [3600, 5200, 7000, 8900, 11100, 14150, 19000]

    DROPs = [[0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0]]
    row = 0

    for x in lambdas:
        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_ZERO:" in line:
                DROPs[row][0]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_ONE:" in line:
                DROPs[row][1]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_TWO:" in line:
                DROPs[row][2]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_THREE:" in line:
                DROPs[row][3]=line.split(":")[1].split("\n")[0]
                break
        r.close()
        
        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_FOUR:" in line:
                DROPs[row][4]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_FIVE:" in line:
                DROPs[row][5]=line.split(":")[1].split("\n")[0]
                break
        r.close()


        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_SIX:" in line:
                DROPs[row][6]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_SEVEN:" in line:
                DROPs[row][7]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        row = row + 1

    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/pFabric_packet_drops_perQueue_WS.dat', 'w')
    w.write("#    ZERO    ONE    TWO    THREE    FOUR   FIVE    SIX     SEVEN\n")
    w.write("3600   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[0][0], DROPs[0][1], DROPs[0][2], DROPs[0][3], DROPs[0][4], DROPs[0][5], DROPs[0][6], DROPs[0][7]))
    w.write("5200   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[1][0], DROPs[1][1], DROPs[1][2], DROPs[1][3], DROPs[1][4], DROPs[1][5], DROPs[1][6], DROPs[1][7]))
    w.write("7000   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[2][0], DROPs[2][1], DROPs[2][2], DROPs[2][3], DROPs[2][4], DROPs[2][5], DROPs[2][6], DROPs[2][7]))
    w.write("8900   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[3][0], DROPs[3][1], DROPs[3][2], DROPs[3][3], DROPs[3][4], DROPs[3][5], DROPs[3][6], DROPs[3][7]))
    w.write("11100   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[4][0], DROPs[4][1], DROPs[4][2], DROPs[4][3], DROPs[4][4], DROPs[4][5], DROPs[4][6], DROPs[4][7]))
    w.write("14150   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[5][0], DROPs[5][1], DROPs[5][2], DROPs[5][3], DROPs[5][4], DROPs[5][5], DROPs[5][6], DROPs[5][7]))
    w.write("19000   %s    %s    %s    %s    %s    %s    %s    %s\n" % (DROPs[6][0], DROPs[6][1], DROPs[6][2], DROPs[6][3], DROPs[6][4], DROPs[6][5], DROPs[6][6], DROPs[6][7]))
    w.close()


