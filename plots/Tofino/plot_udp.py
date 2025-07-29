import sys, os, time, subprocess, random
import threading
from multiprocessing import Process
import matplotlib.pyplot as plt
import numpy as np
from utils import *
import seaborn as sns

set_paper_FCT()
colors=['tab:red','tab:green','tab:blue','tab:orange']
# colors = sns.color_palette("dark", n_colors=4)

linestyles = ['-', '--', ":"]
plt.rc('font',**{'size': 16, 'family': 'Arial' })
plt.rc('pdf',fonttype = 42)
print("Current working directory:", os.getcwd())
def parse_udp_results():
    fig, ax = plt.subplots()
    num_clients=4
    f_list = [[], [], [], []]
    for x in range(num_clients):
        print(x+1)
        cmd = "cat server_run_%s.log | grep 'rx:' | grep 'core %d' | awk -F [' |\t']+ '{print $7}'" % (sys.argv[1],x + 1)
        # print(cmd)
        out_tput = subprocess.check_output(cmd.encode(), shell=True).decode().strip('\n').split('\n')
        print(out_tput)
        #print(out_tput)
        res_tput = []
        for tput in out_tput:
            res_tput.append(float(tput))
        # print ("plot_udp_"  + str(x+1) + "=", res_tput)
        # f_list[x] = res_tput[40:]
        f_list[x] = res_tput
    for func in f_list:
        for i in range(len(func)):
            func[i] = func[i] / 1000000000.0
    ax.set_xlim(0, 20)
    ax.set_xticks(np.arange(0, 21, step=5))
    ax.set_xlabel('Time [s]')
    ax.xaxis.set_ticks_position('bottom')
    ax.set_ylabel('Throughput [Gbps]')
    ax.set_ylim(ymin=0, ymax=20)
    ax.yaxis.set_ticks_position('left')

    min_len = min(min(len(f_list[0]), len(f_list[1])), min(len(f_list[2]), len(f_list[3])))
    print(min_len)
    min_len = 130


        
    idx = [i+1 for i in range(min_len)]
    for i in range(min_len):
        idx[i] = idx[i] * 20.0 / (min_len)
        
    plt.plot(idx, f_list[0][0:min_len], label='Flow 1',\
    color=colors[0],  lw=2.5, linestyle=linestyles[0], clip_on=False)

    plt.plot(idx, f_list[1][0:min_len], label='Flow 2',\
    color=colors[1],  lw=2.5, linestyle=linestyles[0], clip_on=False)

    plt.plot(idx, f_list[2][0:min_len], label='Flow 3',\
    color=colors[2], lw=2.5, linestyle=linestyles[0], clip_on=False)

    plt.plot(idx, f_list[3][0:min_len], label='Flow 4',\
    color=colors[3],lw=2.5, linestyle=linestyles[0], clip_on=False)

    l = plt.legend(loc='upper right', numpoints=1, prop={'size':14}, labelspacing=0.36)
    l.set_frame_on(True)
    plt.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
    # plt.show()
    plt.savefig("tofino_udp_%s.pdf"%(sys.argv[1]) , bbox_inches='tight')
    # print('flow1:',f_list[0])
    # print('flow2:',f_list[1])
    # print('flow3:',f_list[2])
    # print('flow4:',f_list[3])

if __name__ == "__main__":
    parse_udp_results()