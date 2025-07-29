import matplotlib.pyplot as plt
import numpy as np
import glob
#from itertools import izip
from utils import *
# os.chdir(".")
import os
import re

# Some example data to display
ExpPIFO_dm=[]
ExpPIFO_ws=[]

SPPIFO_dm=[]

SPPIFO_ws=[]

PIFO_ws=[]
PIFO_dm=[]

#set_paper_FCT()
set_paper_rcs_fairness()
file = "pFabric_geq_1MB_throughput_mean_Gbps_dm.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_dm.append(float(l[3]))
        SPPIFO_dm.append(float(l[4]))
        ExpPIFO_dm.append(float(l[5]))




file = "pFabric_geq_1MB_throughput_mean_Gbps_ws.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_ws.append(float(l[3]))
        SPPIFO_ws.append(float(l[4]))
        ExpPIFO_ws.append(float(l[5]))
    


fig, axs = plt.subplots(1,1)
axs.plot(SPPIFO_ws,label="SPPIFO",color='tab:blue', lw=1.5,marker='D', ls='--',ms=5, mfc='none')
axs.plot(PIFO_ws,label="PIFO",color='tab:red', lw=1.5,marker='s', ls=':',ms=5, mfc='none')
axs.plot(ExpPIFO_ws,label="Exp-PIFO",color='tab:green', lw=1.5,marker='o',ms=5, mfc='none')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Throughput [Gbps]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,1)
axs.set_yticks(np.arange(0,1.2,0.2))
legend =plt.legend(loc="lower left",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='throughput-ws'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(SPPIFO_dm,label="SPPIFO",color='tab:blue', lw=1.5,marker='D', ls='--',ms=5, mfc='none')
axs.plot(PIFO_dm,label="PIFO",color='tab:red', lw=1.5,marker='s', ls=':',ms=5, mfc='none')
axs.plot(ExpPIFO_dm,label="Exp-PIFO",color='tab:green', lw=1.5,marker='o',ms=5, mfc='none')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Throughput [Gbps]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,1)
axs.set_yticks(np.arange(0,1.2,0.2))
legend =plt.legend(loc="lower left",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='throughput-dm'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()



# axs[0, 2].set_ylim(0,100)
# axs[0, 2].set_yticks(np.arange(0,120,20))

# axs[1, 2].set_ylim(0,100)
# axs[1, 2].set_yticks(np.arange(0,120,20))



# axs[0, 1].set_ylim(0,3)
# axs[0, 1].set_yticks(np.arange(0,3.5,0.5))
# axs[1, 1].set_ylim(0,1)
# axs[1, 1].set_yticks(np.arange(0,1.2,0.2))

# axs[0, 0].set_ylim(0,1)
# axs[0, 0].set_yticks(np.arange(0,1.2,0.2))
# # axs[0, 0].set_xticks(np.arange(0,1,0.2))
# axs[1, 0].set_ylim(0,0.30)
# axs[1, 0].set_yticks(np.arange(0,0.35,0.05))

# xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
# for ax in axs.flat:
#     ax.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
#     # ax.set_xlabel('Load (\%)')
#     # ax.set_ylabel('FCT')
#     ax.set_xticks(range(0,7))
#     ax.set_xticklabels([str(i) for i in xlabeles])
# legend =plt.legend(loc="best",numpoints=1, frameon=False, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=12)

# fig.add_subplot(111, frameon=False)
# # hide tick and tick label of the big axis
# plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
# # plt.xlabel(" Load ",fontsize=16)
# # plt.ylabel(" FCT [ms] ",fontsize=16)
# fig.text(0.5, 0.04, 'Load', ha='center',fontsize=16)
# fig.text(0.0, 0.5, 'FCT [ms]', va='center', rotation='vertical',fontsize=16)
# plt.tight_layout()

# # Hide x labels and tick labels for top plots and y ticks for right plots.
# # for ax in axs.flat:
# #     ax.label_outer()

# name='FCT-ws-dm'
# plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
# plt.close()