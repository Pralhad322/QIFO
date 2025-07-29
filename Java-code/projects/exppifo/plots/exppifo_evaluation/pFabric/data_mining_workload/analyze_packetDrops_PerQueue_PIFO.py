import math

if __name__ == '__main__':

    # Mean global flow completion time vs. utilization pFabric
    lambdas = [4000, 6000, 10000, 15000, 22500, 37000, 60000]

    DROPs = [[0,0],
            [0,0],
            [0,0],
            [0,0],
            [0,0],
            [0,0],
            [0,0]]
    row = 0

    for x in lambdas:
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/PIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_ZERO:" in line:
                DROPs[row][0]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/PIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "PACKETS_DROPPED_ONE:" in line:
                DROPs[row][1]=line.split(":")[1].split("\n")[0]
                break
        r.close()
        
        row = row + 1

    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/pFabric_packet_drops_perQueue_DM_PIFO.dat', 'w')
    w.write("#    ZERO    ONE    TWO    THREE    FOUR   FIVE    SIX     SEVEN\n")
    w.write("4000    %s    %s    \n" % (DROPs[0][0], DROPs[0][1]))
    w.write("6000    %s    %s    \n" % (DROPs[1][0], DROPs[1][1]))
    w.write("10000   %s    %s    \n" % (DROPs[2][0], DROPs[2][1]))
    w.write("15000   %s    %s    \n" % (DROPs[3][0], DROPs[3][1]))
    w.write("22500   %s    %s    \n" % (DROPs[4][0], DROPs[4][1]))
    w.write("37000   %s    %s    \n" % (DROPs[5][0], DROPs[5][1]))
    w.write("60000   %s    %s    \n" % (DROPs[6][0], DROPs[6][1]))
    w.close()


