import matplotlib.pyplot as plt
import numpy as np
import glob
#from itertools import izip
from utils import *
# os.chdir(".")
import os
import re

ExpPIFO_99FCT_ws=[]
ExpPIFO_mean_small_ws=[]
ExpPIFO_large_ws=[]

SPPIFO_99FCT_ws=[]
SPPIFO_mean_small_ws=[]
SPPIFO_large_ws=[]

PIFO_99FCT_ws=[]
PIFO_mean_small_ws=[]
PIFO_large_ws=[]

QIFO_99FCT_ws=[]
QIFO_mean_small_ws=[]
QIFO_large_ws=[]


set_paper_FCT()
file = "projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/pFabric_less_100KB_99th_fct_ms_ws_8queue.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall(r"[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_99FCT_ws.append(float(l[3]))
        SPPIFO_99FCT_ws.append(float(l[4]))
        ExpPIFO_99FCT_ws.append(float(l[5]))  
        QIFO_99FCT_ws.append(float(l[6]))

   
file = "projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/pFabric_less_100KB_mean_fct_ms_ws_8queue.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall(r"[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_mean_small_ws.append(float(l[3]))
        SPPIFO_mean_small_ws.append(float(l[4]))
        ExpPIFO_mean_small_ws.append(float(l[5]))
        QIFO_mean_small_ws.append(float(l[6]))

file = "projects/exppifo/plots/exppifo_evaluation/pFabric/web_search_workload/pFabric_geq_1MB_mean_fct_ms_ws_8queue.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines):
    l=re.findall(r"[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        PIFO_large_ws.append(float(l[3]))
        SPPIFO_large_ws.append(float(l[4]))
        ExpPIFO_large_ws.append(float(l[5]))
        QIFO_large_ws.append(float(l[6]))

fig, axs = plt.subplots(1,1)
axs.plot(SPPIFO_mean_small_ws,label="SPPIFO",color='tab:blue', lw=1.75,marker='D', ls='--',ms=6, mfc='none')
axs.plot(PIFO_mean_small_ws,label="PIFO",color='tab:red', lw=1.75,marker='s', ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws,label="Exp-PIFO",color='tab:green', lw=1.75,marker='o',ms=6, mfc='none')
axs.plot(QIFO_mean_small_ws,label="QIFO",color='tab:orange', lw=1.75,marker='^', ls='-',ms=6, mfc='none')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,1)
axs.set_yticks(np.arange(0,1.2,0.2))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()
name='FCT-small-ws'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(SPPIFO_99FCT_ws,label="SPPIFO",color='tab:blue', lw=1.75,marker='D', ls='--',ms=6, mfc='none')
axs.plot(PIFO_99FCT_ws,label="PIFO",color='tab:red', lw=1.75,marker='s', ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws,label="Exp-PIFO",color='tab:green', lw=1.75,marker='o',ms=6, mfc='none')
axs.plot(QIFO_99FCT_ws,label="QIFO",color='tab:orange', lw=1.75,marker='^', ls='-',ms=6, mfc='none')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,3.5)
axs.set_yticks(np.arange(0,4.,0.5))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()
name='FCT-99small-ws'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(SPPIFO_large_ws,label="SPPIFO",color='tab:blue', lw=1.75,marker='D', ls='--',ms=6, mfc='none')
axs.plot(PIFO_large_ws,label="PIFO",color='tab:red', lw=1.75,marker='s', ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws,label="Exp-PIFO",color='tab:green', lw=1.75,marker='o',ms=6, mfc='none')
axs.plot(QIFO_large_ws,label="QIFO",color='tab:orange', lw=1.75,marker='^', ls='-',ms=6, mfc='none')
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
name='FCT-large-ws'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

