import matplotlib.pyplot as plt
import numpy as np
import glob
#from itertools import izip
from utils import *
# os.chdir(".")
import os
import re

# Some example data to display
ExpPIFO_99FCT_dm_4queue=[]
ExpPIFO_mean_small_dm_4queue=[]
ExpPIFO_large_dm_4queue=[]
ExpPIFO_99FCT_ws_4queue=[]
ExpPIFO_mean_small_ws_4queue=[]
ExpPIFO_large_ws_4queue=[]

ExpPIFO_99FCT_dm_8queue=[]
ExpPIFO_mean_small_dm_8queue=[]
ExpPIFO_large_dm_8queue=[]
ExpPIFO_99FCT_ws_8queue=[]
ExpPIFO_mean_small_ws_8queue=[]
ExpPIFO_large_ws_8queue=[]


ExpPIFO_99FCT_dm_16queue=[]
ExpPIFO_mean_small_dm_16queue=[]
ExpPIFO_large_dm_16queue=[]
ExpPIFO_99FCT_ws_16queue=[]
ExpPIFO_mean_small_ws_16queue=[]
ExpPIFO_large_ws_16queue=[]

set_paper_FCT()
markers=['s', 'o', 'D', '^', 'v', 'x','P']
file = "pFabric_less_100KB_99th_fct_ms_dm_Q.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_99FCT_dm_4queue.append(float(l[1]))
        ExpPIFO_99FCT_dm_8queue.append(float(l[2]))
        ExpPIFO_99FCT_dm_16queue.append(float(l[3]))

file = "pFabric_less_100KB_99th_fct_ms_ws_Q.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_99FCT_ws_4queue.append(float(l[1]))
        ExpPIFO_99FCT_ws_8queue.append(float(l[2]))
        ExpPIFO_99FCT_ws_16queue.append(float(l[3]))    


file = "pFabric_less_100KB_mean_fct_ms_dm_Q.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_mean_small_dm_4queue.append(float(l[1]))
        ExpPIFO_mean_small_dm_8queue.append(float(l[2]))
        ExpPIFO_mean_small_dm_16queue.append(float(l[3]))
    
file = "pFabric_less_100KB_mean_fct_ms_ws_Q.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_mean_small_ws_4queue.append(float(l[1]))
        ExpPIFO_mean_small_ws_8queue.append(float(l[2]))
        ExpPIFO_mean_small_ws_16queue.append(float(l[3]))


file = "pFabric_geq_1MB_mean_fct_ms_dm_Q.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_large_dm_4queue.append(float(l[1]))
        ExpPIFO_large_dm_8queue.append(float(l[2]))
        ExpPIFO_large_dm_16queue.append(float(l[3]))

file = "pFabric_geq_1MB_mean_fct_ms_ws_Q.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_large_ws_4queue.append(float(l[1]))
        ExpPIFO_large_ws_8queue.append(float(l[2]))
        ExpPIFO_large_ws_16queue.append(float(l[3]))


fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_mean_small_ws_4queue,label=" M  = 4",color='tab:blue', lw=1.75,marker=markers[0], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_8queue,label=" M  = 8",color='tab:red', lw=1.75,marker=markers[1], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_16queue,label=" M  = 16",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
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
plt.savefig('%s_Q.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_99FCT_ws_4queue,label=" M  = 4",color='tab:blue', lw=1.75,marker=markers[0], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_8queue,label=" M  = 8",color='tab:red', lw=1.75,marker=markers[1],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_16queue,label=" M  = 16",color='tab:green', lw=1.75,marker=markers[2], ls='-',ms=6, mfc='none')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,3.5)
axs.set_yticks(np.arange(0,4,0.5))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-99small-ws'
plt.savefig('%s_Q.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_large_ws_4queue,label=" M  = 4",color='tab:blue', lw=1.75,marker=markers[0], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_8queue,label=" M  = 8",color='tab:red', lw=1.75,marker=markers[1],ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_16queue,label=" M  = 16",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
# axs[0, 2].set_title('Average large WS')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,150)
axs.set_yticks(np.arange(0,175,25))
legend =plt.legend(loc="lower right",numpoints=1, frameon=True, ncol=1, columnspacing=0.8, handletextpad=0.2, fontsize=9)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-large-ws'
plt.savefig('%s_Q.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_mean_small_dm_4queue,label=" M  = 4",color='tab:blue', lw=1.75,marker=markers[0], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_8queue,label=" M  = 8",color='tab:red', lw=1.75,marker=markers[1], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_16queue,label=" M  = 16",color='tab:green', lw=1.75,marker=markers[2], ls='-',ms=6, mfc='none')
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
plt.savefig('%s_Q.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()


fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_99FCT_dm_4queue,label=" M  = 4",color='tab:blue', lw=1.75,marker=markers[0], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_8queue,label=" M  = 8",color='tab:red', lw=1.75,marker=markers[1], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_16queue,label=" M  = 16",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')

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
plt.savefig('%s_Q.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_large_dm_4queue,label=" M  = 4",color='tab:blue', lw=1.75,marker=markers[0], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_8queue,label=" M  = 8",color='tab:red', lw=1.75,marker=markers[1], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_16queue,label=" M  = 16",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
# axs[1, 2].set_title('Average large DM')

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
plt.savefig('%s_Q.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()
