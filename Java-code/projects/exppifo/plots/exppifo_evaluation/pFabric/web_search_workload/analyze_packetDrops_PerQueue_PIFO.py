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

    DROPs = [[0,0],
            [0,0],
            [0,0],
            [0,0],
            [0,0],
            [0,0],
            [0,0]]
    row = 0

    for x in lambdas:
        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/PIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_ZERO:" in line:
                DROPs[row][0]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/web_search_workload/"+str(x)+"/PIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_ONE:" in line:
                DROPs[row][1]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        
        row = row + 1

    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/pFabric_packet_drops_perQueue_WS_PIFO.dat', 'w')
    w.write("#    ZERO    ONE    TWO    THREE    FOUR   FIVE    SIX     SEVEN\n")
    w.write("3600   %s    %s        \n" % (DROPs[0][0], DROPs[0][1]))
    w.write("5200   %s    %s        \n" % (DROPs[1][0], DROPs[1][1]))
    w.write("7000   %s    %s        \n" % (DROPs[2][0], DROPs[2][1]))
    w.write("8900   %s    %s        \n" % (DROPs[3][0], DROPs[3][1]))
    w.write("11100   %s    %s        \n" % (DROPs[4][0], DROPs[4][1]))
    w.write("14150   %s    %s   \n" % (DROPs[5][0], DROPs[5][1]))
    w.write("19000   %s    %s   \n" % (DROPs[6][0], DROPs[6][1]))
    w.close()


