import matplotlib.pyplot as plt
import numpy as np
import glob
#from itertools import izip
from utils import *
# os.chdir(".")
import os
import re

# Some example data to display
ExpPIFO_99FCT_dm_w1000=[]
ExpPIFO_mean_small_dm_w1000=[]
ExpPIFO_large_dm_w1000=[]
ExpPIFO_99FCT_ws_w1000=[]
ExpPIFO_mean_small_ws_w1000=[]
ExpPIFO_large_ws_w1000=[]

ExpPIFO_99FCT_dm_w2000=[]
ExpPIFO_mean_small_dm_w2000=[]
ExpPIFO_large_dm_w2000=[]
ExpPIFO_99FCT_ws_w2000=[]
ExpPIFO_mean_small_ws_w2000=[]
ExpPIFO_large_ws_w2000=[]


ExpPIFO_99FCT_dm_w5000=[]
ExpPIFO_mean_small_dm_w5000=[]
ExpPIFO_large_dm_w5000=[]
ExpPIFO_99FCT_ws_w5000=[]
ExpPIFO_mean_small_ws_w5000=[]
ExpPIFO_large_ws_w5000=[]

# For w10
ExpPIFO_99FCT_dm_w10 = []
ExpPIFO_mean_small_dm_w10 = []
ExpPIFO_large_dm_w10 = []
ExpPIFO_99FCT_ws_w10 = []
ExpPIFO_mean_small_ws_w10 = []
ExpPIFO_large_ws_w10 = []

# For w10000
ExpPIFO_99FCT_dm_w10000 = []
ExpPIFO_mean_small_dm_w10000 = []
ExpPIFO_large_dm_w10000 = []
ExpPIFO_99FCT_ws_w10000 = []
ExpPIFO_mean_small_ws_w10000 = []
ExpPIFO_large_ws_w10000 = []

# For w100000
ExpPIFO_99FCT_dm_w100000 = []
ExpPIFO_mean_small_dm_w100000 = []
ExpPIFO_large_dm_w100000 = []
ExpPIFO_99FCT_ws_w100000 = []
ExpPIFO_mean_small_ws_w100000 = []
ExpPIFO_large_ws_w100000 = []

# For w1000000
ExpPIFO_99FCT_dm_w1000000 = []
ExpPIFO_mean_small_dm_w1000000 = []
ExpPIFO_large_dm_w1000000 = []
ExpPIFO_99FCT_ws_w1000000 = []
ExpPIFO_mean_small_ws_w1000000 = []
ExpPIFO_large_ws_w1000000 = []

markers=['s', 'o', 'D', '^', 'v', 'x','P']

set_paper_FCT()
################

import re

file = "pFabric_less_100KB_99th_fct_ms_dm_window.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_99FCT_dm_w10.append(float(l[1]))
        ExpPIFO_99FCT_dm_w1000.append(float(l[2]))
        ExpPIFO_99FCT_dm_w2000.append(float(l[3]))
        ExpPIFO_99FCT_dm_w5000.append(float(l[4]))
        ExpPIFO_99FCT_dm_w10000.append(float(l[5]))
        ExpPIFO_99FCT_dm_w100000.append(float(l[6]))
        ExpPIFO_99FCT_dm_w1000000.append(float(l[7]))

file = "pFabric_less_100KB_99th_fct_ms_ws_window.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_99FCT_ws_w10.append(float(l[1]))
        ExpPIFO_99FCT_ws_w1000.append(float(l[2]))
        ExpPIFO_99FCT_ws_w2000.append(float(l[3]))
        ExpPIFO_99FCT_ws_w5000.append(float(l[4]))
        ExpPIFO_99FCT_ws_w10000.append(float(l[5]))
        ExpPIFO_99FCT_ws_w100000.append(float(l[6]))
        ExpPIFO_99FCT_ws_w1000000.append(float(l[7]))
   


file = "pFabric_less_100KB_mean_fct_ms_dm_window.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_mean_small_dm_w10.append(float(l[1]))
        ExpPIFO_mean_small_dm_w1000.append(float(l[2]))
        ExpPIFO_mean_small_dm_w2000.append(float(l[3]))
        ExpPIFO_mean_small_dm_w5000.append(float(l[4]))
        ExpPIFO_mean_small_dm_w10000.append(float(l[5]))
        ExpPIFO_mean_small_dm_w100000.append(float(l[6]))
        ExpPIFO_mean_small_dm_w1000000.append(float(l[7]))
    
file = "pFabric_less_100KB_mean_fct_ms_ws_window.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_mean_small_ws_w10.append(float(l[1]))
        ExpPIFO_mean_small_ws_w1000.append(float(l[2]))
        ExpPIFO_mean_small_ws_w2000.append(float(l[3]))
        ExpPIFO_mean_small_ws_w5000.append(float(l[4]))
        ExpPIFO_mean_small_ws_w10000.append(float(l[5]))
        ExpPIFO_mean_small_ws_w100000.append(float(l[6]))
        ExpPIFO_mean_small_ws_w1000000.append(float(l[7]))



file = "pFabric_geq_1MB_mean_fct_ms_dm_window.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_large_dm_w10.append(float(l[1]))
        ExpPIFO_large_dm_w1000.append(float(l[2]))
        ExpPIFO_large_dm_w2000.append(float(l[3]))
        ExpPIFO_large_dm_w5000.append(float(l[4]))
        ExpPIFO_large_dm_w10000.append(float(l[5]))
        ExpPIFO_large_dm_w100000.append(float(l[6]))
        ExpPIFO_large_dm_w1000000.append(float(l[7]))

file = "pFabric_geq_1MB_mean_fct_ms_ws_window.dat"
r = open(file, 'r')
lines = r.readlines()
for i, line in enumerate(lines[1:]):
    l=re.findall("[-+]?[.]?[\d]+(?:,\d\d\d)*[\.]?\d*(?:[eE][-+]?\d+)?", line)
    if len(l)>1:
        ExpPIFO_large_ws_w10.append(float(l[1]))
        ExpPIFO_large_ws_w1000.append(float(l[1]))
        ExpPIFO_large_ws_w2000.append(float(l[2]))
        ExpPIFO_large_ws_w5000.append(float(l[3]))
        ExpPIFO_large_ws_w10000.append(float(l[4]))
        ExpPIFO_large_ws_w100000.append(float(l[5]))
        ExpPIFO_large_ws_w1000000.append(float(l[6]))




fig, axs = plt.subplots(1,1)
print(ExpPIFO_mean_small_dm_w10)
axs.plot(ExpPIFO_mean_small_ws_w10,label="w=10",color='tab:blue', lw=1.75,marker=markers[0], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_w1000,label="w=1000",color='tab:red', lw=1.75,marker=markers[1], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_w2000,label="w=2000",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_w5000,label="w=5000",color='tab:orange', lw=1.75,marker=markers[3], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_w10000,label="w=10000",color='brown', lw=1.75,marker=markers[4], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_w100000,label="w=100000",color='teal', lw=1.75,marker=markers[5], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_ws_w1000000,label="w=1000000",color='purple', lw=1.75,marker=markers[6], ls='--',ms=6, mfc='none')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,1.5)
axs.set_yticks(np.arange(0,1.8,0.3))
legend =plt.legend(loc="upper left",numpoints=1, frameon=True, ncol=3, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-small-ws_w'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_99FCT_ws_w10,label="w=10",color='tab:blue', lw=1.75,marker=markers[0], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_w1000,label="w=1000",color='tab:red', lw=1.75,marker=markers[1],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_w2000,label="w=2000",color='tab:green', lw=1.75,marker=markers[2], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_w5000,label="w=5000",color='tab:orange', lw=1.75,marker=markers[3], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_w10000,label="w=10000",color='brown', lw=1.75,marker=markers[4],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_w100000,label="w=100000",color='teal', lw=1.75,marker=markers[5],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_ws_w1000000,label="w=1000000",color='purple', lw=1.75,marker=markers[6], ls='--',ms=6, mfc='none')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,7)
axs.set_yticks(np.arange(0,8,1))
legend =plt.legend(loc="upper left",numpoints=1, frameon=True, ncol=3, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)

plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-99small-ws_w'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_large_ws_w10,label="w=10",color='tab:blue', lw=1.75,marker=markers[0], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_w1000,label="w=1000",color='tab:red', lw=1.75,marker=markers[1],ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_w2000,label="w=2000",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_w5000,label="w=5000",color='tab:orange', lw=1.75,marker=markers[3], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_w10000,label="w=10000",color='brown', lw=1.75,marker=markers[4],ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_w100000,label="w=100000",color='teal', lw=1.75,marker=markers[5],ms=6, mfc='none')
axs.plot(ExpPIFO_large_ws_w1000000,label="w=1000000",color='purple', lw=1.75,marker=markers[6], ls='--',ms=6, mfc='none')

# axs[0, 2].set_title('Average large WS')
xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,160)
axs.set_yticks(np.arange(0,200,40))
legend =plt.legend(loc="upper left",numpoints=1, frameon=True, ncol=3, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-large-ws_w'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_mean_small_dm_w10,label="w=10",color='tab:blue', lw=1.75,marker=markers[0], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_w1000,label="w=1000",color='tab:red', lw=1.75,marker=markers[1], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_w2000,label="w=2000",color='tab:green', lw=1.75,marker=markers[2], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_w5000,label="w=5000",color='tab:orange', lw=1.75,marker=markers[3], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_w10000,label="w=10000",color='brown', lw=1.75,marker=markers[4], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_w100000,label="w=100000",color='teal', lw=1.75,marker=markers[5], ls='-',ms=6, mfc='none')
axs.plot(ExpPIFO_mean_small_dm_w1000000,label="w=1000000",color='purple', lw=1.75,marker=markers[6], ls='--',ms=6, mfc='none')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,.30)
axs.set_yticks(np.arange(0,0.35,.05))
legend =plt.legend(loc="upper left",numpoints=1, frameon=True, ncol=3, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-small-dm_w'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()


fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_99FCT_dm_w10,label="w=10",color='tab:blue', lw=1.75,marker=markers[0], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_w1000,label="w=1000",color='tab:red', lw=1.75,marker=markers[1], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_w2000,label="w=2000",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_w5000,label="w=5000",color='tab:orange', lw=1.75,marker=markers[3], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_w10000,label="w=10000",color='brown', lw=1.75,marker=markers[4],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_w100000,label="w=100000",color='teal', lw=1.75,marker=markers[5],ms=6, mfc='none')
axs.plot(ExpPIFO_99FCT_dm_w1000000,label="w=1000000",color='purple', lw=1.75,marker=markers[6], ls='--',ms=6, mfc='none')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,1)
axs.set_yticks(np.arange(0,1.2,.2))
legend =plt.legend(loc="upper left",numpoints=1, frameon=True, ncol=3, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-99small-dm_w'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()

fig, axs = plt.subplots(1,1)
axs.plot(ExpPIFO_large_dm_w10,label="w=10",color='tab:blue', lw=1.75,marker=markers[0], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_w1000,label="w=1000",color='tab:red', lw=1.75,marker=markers[1], ls=':',ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_w2000,label="w=2000",color='tab:green', lw=1.75,marker=markers[2],ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_w5000,label="w=5000",color='tab:orange', lw=1.75,marker=markers[3], ls='--',ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_w10000,label="w=10000",color='brown', lw=1.75,marker=markers[4],ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_w100000,label="w=100000",color='teal', lw=1.75,marker=markers[5],ms=6, mfc='none')
axs.plot(ExpPIFO_large_dm_w1000000,label="w=1000000",color='purple', lw=1.75,marker=markers[6], ls='--',ms=6, mfc='none')
# axs[1, 2].set_title('Average large DM')

xlabeles=[0.2,0.3,0.4,0.5,0.6,0.7,0.8]
axs.grid(color='black', ls = '--',dashes=(5, 15), lw = 0.2,alpha=0.65)
axs.set_xlabel('Load')
axs.set_ylabel('Flow completion time [ms]' )
axs.set_xticks(range(0,7))
axs.set_xticklabels([str(i) for i in xlabeles])
axs.set_ylim(0,200)
axs.set_yticks(np.arange(0,240,40))
legend =plt.legend(loc="upper left",numpoints=1, frameon=True, ncol=3, columnspacing=0.8, handletextpad=0.2, fontsize=10)
fig.add_subplot(111, frameon=False)
plt.tick_params(labelcolor='none', which='both', top=False, bottom=False, left=False, right=False)
plt.tight_layout()

name='FCT-large-dm_w'
plt.savefig('%s.pdf'%name,format="pdf", bbox_inches='tight', pad_inches=0.05)
plt.close()
