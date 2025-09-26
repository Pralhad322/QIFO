import matplotlib.pyplot as plt
import numpy as np
import glob
#from itertools import izip
from utils import *
# os.chdir(".")
import os
import re

# Some example data to display
ExpPIFO_99FCT_dm=[]
ExpPIFO_mean_small_dm=[]
ExpPIFO_large_dm=[]

PIFO_99FCT_dm=[]
PIFO_mean_small_dm=[]
PIFO_large_dm=[]


file = "projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/pFabric_less_100KB_99th_fct_ms_dm_infiQueueSize.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_99FCT_dm.append(float(l[3]))
        ExpPIFO_99FCT_dm.append(float(l[5]))


file = "projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/pFabric_less_100KB_mean_fct_ms_dm_infiQueueSize.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_mean_small_dm.append(float(l[3]))
        ExpPIFO_mean_small_dm.append(float(l[5]))
    

file = "projects/exppifo/plots/exppifo_evaluation/pFabric/data_mining_workload_infi/pFabric_geq_1MB_mean_fct_ms_dm_infiQueueSize.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_large_dm.append(float(l[3]))
        ExpPIFO_large_dm.append(float(l[5]))


fig, axs = plt.subplots(1,1)
axs.plot(PIFO_mean_small_dm,label="PIFO",color='tab:red', lw=1.75,marker='s', ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm,label="Exp-PIFO",color='tab:green', lw=1.75,marker='o', ls='-',ms=6, mfc='none')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,.30)
axs.set_yticks(np.arange(0,0.35,.05))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-small-dm'
plt.savefig('%s_infiQueueSize.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()


fig, axs = plt.subplots(1,1)
axs.plot(PIFO_99FCT_dm,label="PIFO",color='tab:red', lw=1.75,marker='s', ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm,label="Exp-PIFO",color='tab:green', lw=1.75,marker='o',ms=6, mfc='none')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,0.7)
axs.set_yticks(np.arange(0,0.8,.10))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-99small-dm'
plt.savefig('%s_infiQueueSize.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(PIFO_large_dm,label="PIFO",color='tab:red', lw=1.75,marker='s', ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm,label="Exp-PIFO",color='tab:green', lw=1.75,marker='o',ms=6, mfc='none')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,100)
axs.set_yticks(np.arange(0,120,20))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-large-dm'
plt.savefig('%s_infiQueueSize.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()
