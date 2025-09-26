import math

if __name__ == '__main__':

    # Mean global flow completion time vs. utilization pFabric
    lambdas = [4000, 6000, 10000, 15000, 22500, 37000, 60000]

    FCTs = [[0,0,0,0,0,0],
            [0,0,0,0,0,0],
            [0,0,0,0,0,0],
            [0,0,0,0,0,0],
            [0,0,0,0,0,0],
            [0,0,0,0,0,0],
            [0,0,0,0,0,0]]
    row = 0

    for x in lambdas:
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/TCP/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "TCP_FAST_RETRANSMIT:" in line:
                FCTs[row][0]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/DCTCP/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "TCP_FAST_RETRANSMIT:" in line:
                FCTs[row][1]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/PIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "TCP_FAST_RETRANSMIT:" in line:
                FCTs[row][2]=line.split(":")[1].split("\n")[0]
                break
        r.close()

        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/SPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "TCP_FAST_RETRANSMIT:" in line:
                FCTs[row][3]=line.split(":")[1].split("\n")[0]
                break
        r.close()
        
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/EXPPIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "TCP_FAST_RETRANSMIT:" in line:
                FCTs[row][4]=line.split(":")[1].split("\n")[0]
                break
        r.close()
        
        file = "temp/exppifo/exppifo_evaluation/pFabric/data_mining_workload/"+str(x)+"/QIFO/statistics.log"
        r = open(file, 'r')
        lines = r.readlines()
        for i, line in enumerate(lines):
            if "TCP_FAST_RETRANSMIT:" in line:
                FCTs[row][5]=line.split(":")[1].split("\n")[0]
                break
        r.close()
        row = row + 1

    print(';;;',FCTs[0][1])
    w = open('projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload/pFabric_packet_retransmits_DM.dat', 'w')
    w.write("#    TCP    DCTCP    PIFO    SPPIFO    EXPPIFO    QIFO\n")
    w.write("4000    %s    %s    %s    %s    %s    %s    \n" % (FCTs[0][0], FCTs[0][1], FCTs[0][2], FCTs[0][3], FCTs[0][4], FCTs[0][5]))
    w.write("6000    %s    %s    %s    %s    %s    %s    \n" % (FCTs[1][0], FCTs[1][1], FCTs[1][2], FCTs[1][3], FCTs[1][4], FCTs[1][5]))
    w.write("10000   %s    %s    %s    %s    %s    %s    \n" % (FCTs[2][0], FCTs[2][1], FCTs[2][2], FCTs[2][3], FCTs[2][4], FCTs[2][5]))
    w.write("15000   %s    %s    %s    %s    %s    %s    \n" % (FCTs[3][0], FCTs[3][1], FCTs[3][2], FCTs[3][3], FCTs[3][4], FCTs[3][5]))
    w.write("22500   %s    %s    %s    %s    %s    %s    \n" % (FCTs[4][0], FCTs[4][1], FCTs[4][2], FCTs[4][3], FCTs[4][4], FCTs[4][5]))
    w.write("37000   %s    %s    %s    %s    %s    %s    \n" % (FCTs[5][0], FCTs[5][1], FCTs[5][2], FCTs[5][3], FCTs[5][4], FCTs[5][5]))
    w.write("60000   %s    %s    %s    %s    %s    %s    \n" % (FCTs[6][0], FCTs[6][1], FCTs[6][2], FCTs[6][3], FCTs[6][4], FCTs[6][5]))
    w.close()


